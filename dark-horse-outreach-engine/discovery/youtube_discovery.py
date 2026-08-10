"""YouTube Data API v3 discovery module.

Finds candidate channels matching the ICP keyword sets, pulls stats,
recent upload cadence, and rough engagement rate. Uses plain REST calls
via `requests` (no google-api-python-client dependency).

Fails gracefully: any HTTP error (quota exhausted, key invalid, network
issue) is logged and the affected keyword/channel is skipped rather than
retried in a loop.
"""

import os
import sys
import time
from datetime import datetime, timezone

import requests

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import config
from link_extraction import extract_links

API_BASE = "https://www.googleapis.com/youtube/v3"

# Broadening the search keywords (client direction, 2026-08-09) means
# discovery now fires far more individual per-channel requests (a
# playlistItems + videos call per candidate channel) than the "quota
# units" budgeting in the README accounts for. That volume was enough to
# trip Google's short-window per-user rate limit (HTTP 429 — distinct
# from the 403 daily-quota-exhausted case below, and transient rather
# than fatal), which then cascaded into every subsequent keyword failing
# outright. A small fixed delay plus a short retry-with-backoff on 429
# specifically (never on 403, which really is unrecoverable for the day)
# keeps a full 15-keyword run under that limit instead of dying after the
# first keyword.
_MIN_REQUEST_INTERVAL_SECONDS = 2.0


class YouTubeQuotaError(Exception):
    pass


def _get(endpoint, params, api_key, max_retries=4):
    params = dict(params)
    params["key"] = api_key
    for attempt in range(max_retries):
        time.sleep(_MIN_REQUEST_INTERVAL_SECONDS)
        resp = requests.get(f"{API_BASE}/{endpoint}", params=params, timeout=15)
        if resp.status_code == 429 and attempt < max_retries - 1:
            time.sleep(20 * (attempt + 1))  # 20s, 40s, 60s
            continue
        if resp.status_code == 403:
            raise YouTubeQuotaError(resp.text[:300])
        resp.raise_for_status()
        return resp.json()


def search_channel_ids(keyword, api_key, max_results=25):
    """Search for channels matching a keyword. Returns a list of channelIds."""
    channel_ids = []
    page_token = None
    try:
        while len(channel_ids) < max_results:
            params = {
                "part": "snippet",
                "type": "channel",
                "q": keyword,
                "maxResults": min(50, max_results - len(channel_ids)),
            }
            if page_token:
                params["pageToken"] = page_token
            data = _get("search", params, api_key)
            for item in data.get("items", []):
                cid = item.get("snippet", {}).get("channelId") or item.get("id", {}).get("channelId")
                if cid:
                    channel_ids.append(cid)
            page_token = data.get("nextPageToken")
            if not page_token:
                break
    except YouTubeQuotaError as e:
        print(f"[youtube_discovery] Quota/auth error searching '{keyword}': {e}. Skipping keyword.")
    except requests.RequestException as e:
        print(f"[youtube_discovery] Network error searching '{keyword}': {e}. Skipping keyword.")
    return list(dict.fromkeys(channel_ids))  # dedupe, preserve order


def get_channel_details(channel_ids, api_key):
    """Batch-fetch snippet/statistics/contentDetails for up to 50 channel IDs at a time."""
    results = {}
    try:
        for i in range(0, len(channel_ids), 50):
            batch = channel_ids[i:i + 50]
            params = {
                "part": "snippet,statistics,contentDetails",
                "id": ",".join(batch),
            }
            data = _get("channels", params, api_key)
            for item in data.get("items", []):
                results[item["id"]] = item
    except YouTubeQuotaError as e:
        print(f"[youtube_discovery] Quota/auth error fetching channel details: {e}. Skipping batch.")
    except requests.RequestException as e:
        print(f"[youtube_discovery] Network error fetching channel details: {e}. Skipping batch.")
    return results


def get_recent_video_ids(uploads_playlist_id, api_key, max_results=10):
    """Return list of (video_id, published_at) for the most recent uploads."""
    videos = []
    try:
        params = {
            "part": "snippet",
            "playlistId": uploads_playlist_id,
            "maxResults": max_results,
        }
        data = _get("playlistItems", params, api_key)
        for item in data.get("items", []):
            vid = item.get("snippet", {}).get("resourceId", {}).get("videoId")
            published = item.get("snippet", {}).get("publishedAt")
            if vid:
                videos.append((vid, published))
    except YouTubeQuotaError as e:
        print(f"[youtube_discovery] Quota/auth error fetching uploads playlist: {e}. Skipping.")
    except requests.RequestException as e:
        print(f"[youtube_discovery] Network error fetching uploads playlist: {e}. Skipping.")
    return videos


def get_video_details(video_ids, api_key):
    """Batch-fetch statistics + description for up to 50 video IDs at a time.
    Descriptions are used as a fallback contact-link source — creators often
    put their linktree/booking link/email in each video rather than (or in
    addition to) the channel's About section."""
    results = {}
    if not video_ids:
        return results
    try:
        for i in range(0, len(video_ids), 50):
            batch = video_ids[i:i + 50]
            params = {"part": "statistics,snippet", "id": ",".join(batch)}
            data = _get("videos", params, api_key)
            for item in data.get("items", []):
                results[item["id"]] = {
                    "statistics": item.get("statistics", {}),
                    "description": item.get("snippet", {}).get("description", ""),
                }
    except YouTubeQuotaError as e:
        print(f"[youtube_discovery] Quota/auth error fetching video details: {e}. Skipping batch.")
    except requests.RequestException as e:
        print(f"[youtube_discovery] Network error fetching video details: {e}. Skipping batch.")
    return results


def days_since(iso_timestamp):
    if not iso_timestamp:
        return None
    dt = datetime.fromisoformat(iso_timestamp.replace("Z", "+00:00"))
    return (datetime.now(timezone.utc) - dt).days


def discover_channels(api_key=None, per_keyword_results=25):
    """Run discovery across all configured keywords.

    Returns (candidates, errors) where candidates is a list of raw channel
    dicts (pre-scoring) and errors is a list of human-readable error strings
    for the daily summary.
    """
    api_key = api_key or config.YOUTUBE_API_KEY
    errors = []
    if not api_key:
        errors.append("YOUTUBE_API_KEY not set — YouTube discovery skipped entirely.")
        return [], errors

    candidates = {}
    for keyword, niche in config.KEYWORD_NICHE_MAP.items():
        channel_ids = search_channel_ids(keyword, api_key, max_results=per_keyword_results)
        if not channel_ids:
            continue
        details = get_channel_details(channel_ids, api_key)
        for cid, item in details.items():
            if cid in candidates:
                continue  # already found via another keyword

            snippet = item.get("snippet", {})
            stats = item.get("statistics", {})
            content = item.get("contentDetails", {})

            subscriber_count = int(stats.get("subscriberCount", 0)) if not stats.get("hiddenSubscriberCount") else 0
            uploads_playlist = content.get("relatedPlaylists", {}).get("uploads")

            last_upload_date = None
            days_since_upload = None
            engagement_rate = None
            top3_max_views = None
            video_links = {}

            if uploads_playlist:
                recent_videos = get_recent_video_ids(uploads_playlist, api_key, max_results=10)
                if recent_videos:
                    last_upload_date = recent_videos[0][1]
                    days_since_upload = days_since(last_upload_date)

                    video_ids = [v[0] for v in recent_videos]
                    details_by_video = get_video_details(video_ids, api_key)
                    total_views = total_engagements = counted = 0
                    # recent_videos is ordered most-recent-first (uploads
                    # playlist order), so the first 3 ids are the channel's
                    # 3 latest videos for the view-count floor check.
                    top3_ids = video_ids[:3]
                    top3_views_seen = []
                    for vid in video_ids:
                        detail = details_by_video.get(vid)
                        if not detail:
                            continue
                        vstats = detail["statistics"]
                        views = int(vstats.get("viewCount", 0))
                        likes = int(vstats.get("likeCount", 0))
                        comments = int(vstats.get("commentCount", 0))
                        if vid in top3_ids:
                            top3_views_seen.append(views)
                        if views > 0:
                            total_views += views
                            total_engagements += likes + comments
                            counted += 1
                        # Fill in any link types not already found, checking
                        # most-recent videos first, in case the channel's own
                        # About description has nothing usable.
                        for label, value in extract_links(detail["description"]).items():
                            video_links.setdefault(label, value)
                    if counted and total_views:
                        engagement_rate = round(total_engagements / total_views, 4)
                    if top3_views_seen:
                        top3_max_views = max(top3_views_seen)

            description = snippet.get("description", "")
            links = extract_links(description)
            for label, value in video_links.items():
                links.setdefault(label, value)

            candidates[cid] = {
                "platform": "youtube",
                "channel_id": cid,
                "handle": snippet.get("customUrl") or snippet.get("title"),
                "name": snippet.get("title"),
                "niche": niche,
                "source_keyword": keyword,
                "country": snippet.get("country"),
                "subscriber_count": subscriber_count,
                "video_count": int(stats.get("videoCount", 0)),
                "last_upload_date": last_upload_date,
                "days_since_upload": days_since_upload,
                "engagement_rate": engagement_rate,
                "top3_max_views": top3_max_views,
                "description": description,
                "link_in_bio": links.get("calendly") or links.get("linktree") or links.get("generic_url"),
                "instagram_handle": links.get("instagram"),
                "email": links.get("email"),
                "channel_url": f"https://www.youtube.com/channel/{cid}",
                "avatar_url": snippet.get("thumbnails", {}).get("medium", {}).get("url")
                or snippet.get("thumbnails", {}).get("default", {}).get("url"),
            }

    return list(candidates.values()), errors
