"""ICP scoring and segmentation for discovered channels.

Implements the client-provided lead filter exactly:
- Hard disqualifiers (auto-drop, skip scoring): no contact link, meme/fan/
  aggregator account, inactive 30+ days, out of platform follower range.
  (Already-sent is handled upstream by dedupe.py before this runs.)
- 100-pt rubric: offer clarity (25) + niche match (15) + posting
  consistency (15) + engagement rate (15) + in-range follower count (20,
  flat since it's a hard filter above) + contactable/live link (10).
- Drop anything scoring under MIN_ICP_SCORE (60).
- Segment: established (explicit pricing/testimonials/apply-now/booking
  link/sales page) -> book-a-call funnel, else audience_only -> webinar.

score_candidates() returns (qualified_list, disqualification_counts) so
the daily summary can show exactly why leads were dropped.
"""

import os
import re
import sys

import requests

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import config


def _count_keyword_hits(text, keywords):
    text_lower = (text or "").lower()
    return sum(1 for kw in keywords if kw.lower() in text_lower)


def _has_any_keyword(text, keywords):
    text_lower = (text or "").lower()
    return any(kw.lower() in text_lower for kw in keywords)


def _full_text(candidate):
    return f"{candidate.get('name', '')} {candidate.get('description', '')}"


def _in_platform_range(candidate):
    if candidate.get("platform") != "youtube":
        return False
    count = candidate.get("subscriber_count") or 0
    lo, hi = config.YOUTUBE_FOLLOWER_RANGE
    tol = config.FOLLOWER_RANGE_TOLERANCE_PCT
    return lo * (1 - tol) <= count <= hi * (1 + tol)


def disqualify_reason(candidate):
    """Return a short disqualification reason, or None if the candidate
    clears all hard filters and should proceed to scoring."""

    # No hard block on missing contact info (client direction, 2026-08-09):
    # this was the single largest disqualifier (477 of 1,306 in one run)
    # and most of those channels are real prospects who simply don't list
    # contact info in their description text — the deep-research step finds
    # or confirms real contact info manually. Lack of any extractable
    # contact method is still penalized via _score_contactable below.

    country = candidate.get("country")
    if country and country not in config.TIER_1_COUNTRY_CODES:
        return "non-tier-1 country (declared)"

    full_text = _full_text(candidate)
    if not country and _has_any_keyword(full_text, config.REGIONAL_DISQUALIFY_KEYWORDS):
        return "non-tier-1 market signal (undeclared country)"

    if re.search(config.NON_LATIN_SCRIPT_PATTERN, full_text):
        return "non-English channel (non-Latin script)"

    if _has_any_keyword(full_text, config.FACELESS_DISQUALIFY_KEYWORDS):
        return "faceless/anonymous channel (self-described)"

    description = candidate.get("description") or ""
    # Fragment/hook-style bios ("Mindset | Business | Motivation") are a
    # common style among exactly the established, savvy creators we want,
    # and often contain zero connector stopwords despite being clearly
    # English. Any real English business-offer term (already tracked for
    # the offer-clarity score) is treated as sufficient English-language
    # evidence on its own, bypassing the stopword count entirely.
    if len(description) >= 100 and _count_keyword_hits(full_text, config.OFFER_SIGNAL_KEYWORDS) == 0:
        padded = f" {description.lower()} "
        stopword_hits = sum(1 for w in config.ENGLISH_STOPWORDS if w in padded)
        if stopword_hits < config.MIN_ENGLISH_STOPWORD_HITS:
            return "non-English channel (low English-word density)"

    if _has_any_keyword(full_text, config.MEME_FAN_KEYWORDS):
        return "meme/fan/aggregator/corporate account"

    if _has_any_keyword(full_text, config.EXAM_PREP_DISQUALIFY_KEYWORDS):
        return "exam-prep coaching (UGC keyword collision, not target niche)"

    if _has_any_keyword(full_text, config.RECRUITING_STAFFING_DISQUALIFY_KEYWORDS):
        return "recruiting/staffing/marketplace business, not a coach"

    days_since_upload = candidate.get("days_since_upload")
    if days_since_upload is None or days_since_upload > config.MAX_DAYS_SINCE_UPLOAD:
        return "inactive 30+ days"

    if not _in_platform_range(candidate):
        return "follower/subscriber count out of range"

    # Pool entries discovered before this filter existed never had
    # top3_max_views computed at all (key absent, not just empty) — treat
    # that as "unknown", not a failure, so re-validating the existing pool
    # doesn't wrongly drop legacy entries a live API re-check never ran on.
    if "top3_max_views" in candidate:
        top3_max_views = candidate.get("top3_max_views")
        if top3_max_views is None or top3_max_views < config.MIN_TOP3_VIDEO_VIEWS:
            return "no recent video with enough views (top 3 below threshold)"

    # No hard block on offer/funnel-signal keywords (client direction,
    # 2026-08-10): this was cutting 7% of raw candidates outright, but
    # "no keyword hit" just meant the description didn't happen to use
    # one of OFFER_SIGNAL_KEYWORDS' exact terms, not that there's no real
    # offer — deep research routinely finds a real program/funnel on
    # channels that got hard-disqualified here. Offer clarity is still
    # scored (see _score_offer_clarity, 25 pts) — a channel with truly
    # zero offer signal now scores low and gets caught by MIN_ICP_SCORE
    # instead of being dropped before scoring even runs.

    return None


def _link_is_alive(url, timeout=6):
    """Best-effort check that the contact link actually resolves (catches
    dead Linktrees etc). Any network failure is treated as not-alive rather
    than retried."""
    if not url:
        return False
    check_url = url if url.startswith("http") else f"https://{url}"
    headers = {"User-Agent": "Mozilla/5.0 (compatible; DarkHorseOutreachEngine/1.0)"}
    try:
        resp = requests.head(check_url, allow_redirects=True, timeout=timeout, headers=headers)
        if resp.status_code < 400:
            return True
        # Some servers reject HEAD (405/403) — retry with a light GET.
        resp = requests.get(check_url, allow_redirects=True, timeout=timeout, headers=headers, stream=True)
        return resp.status_code < 400
    except requests.RequestException:
        return False


def _score_offer_clarity(hits):
    return min(25, hits * 5)  # 5 keyword hits maxes this out


def _score_niche_match(full_text):
    return 15 if _has_any_keyword(full_text, config.ALL_NICHE_KEYWORDS) else 0


def _score_consistency(days_since_upload):
    if days_since_upload <= config.CONSISTENCY_ACTIVE_WINDOW_DAYS:
        return 15
    return 8  # already guaranteed <= MAX_DAYS_SINCE_UPLOAD (30) by hard filter


def _score_engagement(rate):
    if rate is None:
        return 0
    if rate >= 0.08:
        return 15
    if rate >= 0.04:
        return 11
    if rate >= 0.015:
        return 6
    if rate > 0:
        return 3
    return 0


def _score_contactable(candidate, link_alive):
    """Full marks if any contact method works: a real email, an Instagram
    handle, or a live external link. A dead link with no other contact
    method scores zero."""
    if candidate.get("email") or candidate.get("instagram_handle"):
        return 10
    return 10 if link_alive else 0


def _make_bio_summary(description, max_len=220):
    text = (description or "").strip().replace("\n", " ")
    text = re.sub(r"\s+", " ", text)
    if len(text) <= max_len:
        return text
    return text[:max_len].rsplit(" ", 1)[0] + "..."


def _is_established(full_text, link_in_bio):
    has_keyword_signal = _count_keyword_hits(full_text, config.ESTABLISHED_SIGNAL_KEYWORDS) > 0
    has_scale_signal = bool(re.search(config.ESTABLISHED_SCALE_PATTERN, full_text, re.IGNORECASE))
    link_lower = (link_in_bio or "").lower()
    has_booking_link = any(term in link_lower for term in config.ESTABLISHED_LINK_TERMS)
    return has_keyword_signal or has_scale_signal or has_booking_link


def score_and_segment(candidate):
    """Returns (enriched_dict, None) if the candidate qualifies for
    scoring, or (None, reason) if it's hard-disqualified."""

    reason = disqualify_reason(candidate)
    if reason:
        return None, reason

    full_text = _full_text(candidate)
    offer_hits = _count_keyword_hits(full_text, config.OFFER_SIGNAL_KEYWORDS)

    # Only bother checking link liveness if email/Instagram aren't already
    # a working contact method — saves a network round-trip per candidate.
    link_alive = False
    if not (candidate.get("email") or candidate.get("instagram_handle")):
        link_alive = _link_is_alive(candidate.get("link_in_bio"))

    icp_score = (
        _score_offer_clarity(offer_hits)
        + _score_niche_match(full_text)
        + _score_consistency(candidate["days_since_upload"])
        + _score_engagement(candidate.get("engagement_rate"))
        + 20  # in-range follower/sub count — guaranteed by the hard filter above
        + _score_contactable(candidate, link_alive)
    )

    segment = "established" if _is_established(full_text, candidate.get("link_in_bio")) else "audience_only"

    enriched = dict(candidate)
    enriched["icp_score"] = icp_score
    enriched["segment"] = segment
    enriched["bio_summary"] = _make_bio_summary(candidate.get("description"))
    enriched["link_alive"] = link_alive
    return enriched, None


def score_candidates(candidates):
    """Score a list of raw candidates. Returns (qualified, disqualification_counts).

    qualified: list of enriched dicts with icp_score >= MIN_ICP_SCORE,
    sorted descending, capped at MAX_PROSPECTS_PER_DAY.
    disqualification_counts: dict of reason -> count, for the daily summary.
    """

    qualified = []
    disqualification_counts = {}

    for c in candidates:
        result, reason = score_and_segment(c)
        if reason:
            disqualification_counts[reason] = disqualification_counts.get(reason, 0) + 1
            continue
        if result["icp_score"] >= config.MIN_ICP_SCORE:
            qualified.append(result)
        else:
            key = "scored below 60"
            disqualification_counts[key] = disqualification_counts.get(key, 0) + 1

    qualified.sort(key=lambda x: x["icp_score"], reverse=True)
    return qualified[: config.MAX_PROSPECTS_PER_DAY], disqualification_counts
