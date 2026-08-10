"""Daily Outreach Engine — YouTube discovery + ICP scoring.

Discovery is YouTube-only. Instagram is cross-reference enrichment, not a
discovery source: instagram_handle is populated only when a qualified
YouTube channel's own description/video descriptions happen to mention one
(see link_extraction.py). There is no Apify/Phantombuster dependency.

This run: discover YouTube channels -> dedupe vs sent_prospects.csv AND
vs prospects already sitting in prospects_scored.json (so today's run
never re-discovers someone already found on a prior day) -> score/segment
-> merge newly-qualified prospects into prospects_scored.json/.csv,
keeping every existing record (including hand-researched icp_research/
override fields) untouched -> print a daily summary. The pool of
prospects accumulates day over day; it is never wiped by a run.
"""

import csv
import json
import os
from datetime import datetime, timezone

from dotenv import load_dotenv

load_dotenv()

import config
from dedupe import filter_unsent
from discovery.youtube_discovery import discover_channels
from scoring.icp_scoring import disqualify_reason, score_candidates

POOL_REVALIDATION_DROPPED_PATH = os.path.join(config.DATA_DIR, "pool_revalidation_dropped.json")

SCORED_CSV_FIELDS = [
    "name", "handle", "platform", "follower_count", "niche", "segment",
    "icp_score", "bio_summary", "link_in_bio", "email", "instagram_handle",
    "youtube_url",
]


def load_existing_scored():
    if not os.path.exists(config.PROSPECTS_SCORED_JSON_PATH):
        return []
    with open(config.PROSPECTS_SCORED_JSON_PATH, encoding="utf-8") as f:
        return json.load(f)


def revalidate_existing_pool(existing):
    """Re-runs today's hard disqualifiers against every prospect already
    sitting in the pool. Filter rules (regional/faceless/English/etc.)
    get added over time, but a prospect discovered before a rule existed
    never gets re-checked against it — the pool accumulates day over day
    and merge_new_prospects() never touches existing records. Without this,
    stale entries that would fail today's rules keep surfacing in every
    future batch (e.g. a pool member that predates the regional-market
    filter but whose own description says "MSME owner").

    Kept entries (including their hand-researched icp_research fields)
    pass through untouched. Dropped entries are removed from the pool and
    written to pool_revalidation_dropped.json instead of silently deleted,
    since some may already have deep research done on them."""
    kept, dropped = [], []
    for p in existing:
        reason = disqualify_reason(p)
        if reason:
            dropped.append({**p, "revalidation_drop_reason": reason})
        else:
            kept.append(p)
    return kept, dropped


def merge_new_prospects(existing, newly_scored):
    """Appends genuinely new (platform, handle) prospects to the existing
    pool. Never overwrites an existing record — a prospect already in the
    file (even bare, pre-research) keeps whatever hand-researched fields
    it has; only prospects not yet known get added."""
    existing_keys = {(p.get("platform"), p.get("handle")) for p in existing}
    added = [p for p in newly_scored if (p.get("platform"), p.get("handle")) not in existing_keys]
    return existing + added, added


def write_raw(candidates):
    with open(config.PROSPECTS_RAW_PATH, "w", encoding="utf-8") as f:
        json.dump(candidates, f, indent=2)


def write_scored_json(scored):
    """Full enriched records (bio, avatar, engagement rate, etc.) — the
    narrow CSV is for human review; page generation reads this instead."""
    with open(config.PROSPECTS_SCORED_JSON_PATH, "w", encoding="utf-8") as f:
        json.dump(scored, f, indent=2)


def write_scored_csv(scored):
    with open(config.PROSPECTS_SCORED_PATH, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=SCORED_CSV_FIELDS)
        writer.writeheader()
        for p in scored:
            writer.writerow({
                "name": p.get("name"),
                "handle": p.get("handle"),
                "platform": p.get("platform"),
                "follower_count": p.get("subscriber_count"),
                "niche": config.NICHE_DISPLAY_NAMES.get(p.get("niche"), p.get("niche")),
                "segment": p.get("segment"),
                "icp_score": p.get("icp_score"),
                "bio_summary": p.get("bio_summary"),
                "link_in_bio": p.get("link_in_bio"),
                "email": p.get("email"),
                "instagram_handle": p.get("instagram_handle"),
                "youtube_url": p.get("channel_url"),
            })


def run():
    errors = []
    print(f"=== Dark Horse Outreach Engine — run started {datetime.now(timezone.utc).isoformat()} ===")

    print("\n[1/3] Discovering YouTube channels...")
    # 25/keyword was tuned before the tier-1-country/English/faceless/view-
    # floor filters existed; stacking all of today's filters on that search
    # depth zeroed out an entire day's run (345 raw -> 0 qualified), and
    # 100/keyword still only yielded 5 (1326 raw). 200/keyword widened the
    # top of the funnel further, but with the 34-keyword set now in place
    # (2026-08-10) that pushed a single nightly run's wall-clock time past
    # 90 minutes and its Claude Code usage past the account's session
    # limit mid-run. Lowered to 50/keyword to keep a full nightly sweep
    # reliably finishing inside both budgets.
    raw_candidates, discovery_errors = discover_channels(per_keyword_results=50)
    errors.extend(discovery_errors)
    print(f"  Found {len(raw_candidates)} raw candidates across {len(config.KEYWORD_NICHE_MAP)} keywords.")

    print("\n[2/3] Deduping against sent_prospects.csv and existing prospect pool...")
    deduped = filter_unsent(raw_candidates)
    existing_scored = load_existing_scored()

    existing_scored, revalidation_dropped = revalidate_existing_pool(existing_scored)
    if revalidation_dropped:
        prior_dropped = []
        if os.path.exists(POOL_REVALIDATION_DROPPED_PATH):
            with open(POOL_REVALIDATION_DROPPED_PATH, encoding="utf-8") as f:
                prior_dropped = json.load(f)
        with open(POOL_REVALIDATION_DROPPED_PATH, "w", encoding="utf-8") as f:
            json.dump(prior_dropped + revalidation_dropped, f, indent=2)
        print(f"  Re-validated existing pool against current filters: {len(revalidation_dropped)} entries now fail and were removed (see {POOL_REVALIDATION_DROPPED_PATH}):")
        for p in revalidation_dropped:
            print(f"    - {p.get('handle')}: {p.get('revalidation_drop_reason')}")

    existing_keys = {(p.get("platform"), p.get("handle")) for p in existing_scored}
    deduped = [c for c in deduped if (c.get("platform"), c.get("handle")) not in existing_keys]
    print(f"  {len(raw_candidates) - len(deduped)} already-contacted or already-known candidates removed.")

    write_raw(deduped)

    print("\n[3/3] Scoring and segmenting...")
    scored, disqualification_counts = score_candidates(deduped)
    merged, added = merge_new_prospects(existing_scored, scored)
    write_scored_csv(merged)
    write_scored_json(merged)
    scored = added  # daily summary below reports on what THIS run added

    established = sum(1 for p in scored if p["segment"] == "established")
    audience_only = sum(1 for p in scored if p["segment"] == "audience_only")
    with_instagram = sum(1 for p in scored if p.get("instagram_handle"))

    print("\n=== Daily Summary ===")
    print(f"Total scraped (pre-filter):  {len(raw_candidates)}")
    print(f"Total qualified (score>={config.MIN_ICP_SCORE}): {len(scored)}")
    print(f"Total prospect pool (all-time, in prospects_scored.json): {len(merged)}")
    print(f"  - established (book-a-call funnel): {established}")
    print(f"  - audience_only (webinar funnel):    {audience_only}")
    print(f"  - with an Instagram handle found:    {with_instagram}")
    if disqualification_counts:
        print(f"Disqualified breakdown ({sum(disqualification_counts.values())} total):")
        for reason, count in sorted(disqualification_counts.items(), key=lambda x: -x[1]):
            print(f"  - {reason}: {count}")
    if errors:
        print(f"Errors/gaps ({len(errors)}):")
        for e in errors:
            print(f"  - {e}")
    else:
        print("Errors/gaps: none")
    print(f"\nRaw candidates:   {config.PROSPECTS_RAW_PATH}")
    print(f"Scored prospects: {config.PROSPECTS_SCORED_PATH}")
    print(f"Scored (full):    {config.PROSPECTS_SCORED_JSON_PATH}")
    print("\nNext step: run `python -m pagegen.generate_pages` to build landing pages for these prospects.")


if __name__ == "__main__":
    run()
