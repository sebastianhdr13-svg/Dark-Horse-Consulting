# Dark Horse Outreach Engine

Automated daily prospecting pipeline for Dark Horse Marketing. Prepares
outreach *assets only* — nothing is ever sent automatically. You review
`prospects_scored.csv` and send DMs/Looms yourself.

## Current phase: 2 of 3 (YouTube discovery + ICP scoring)

Discovery is **YouTube-only** — the official YouTube Data API v3, free, no
ToS gray area. There is no Apify/Phantombuster/scraping dependency of any
kind. Instagram is not a discovery source: `instagram_handle` is populated
only as **free cross-reference enrichment** when a qualified YouTube
channel's own description or a recent video's description happens to
mention an Instagram handle or link — same regex-based extraction as email.
Instagram-only accounts with no YouTube presence are out of scope by
design; this system will not find them.

Built so far:
- YouTube Data API v3 discovery (`discovery/youtube_discovery.py`) — tested against live data
- Shared link/email/Instagram-handle extraction (`link_extraction.py`)
- ICP scoring + segmentation (`scoring/icp_scoring.py`)
- Dedupe against `data/sent_prospects.csv`, keyed on (platform, handle)
- Orchestrator + daily summary (`main.py`)

Not built yet (next phase):
- Landing page generation (book-a-call / webinar funnel templates)
- GitHub Pages deployment
- `outreach_tracker.csv` append step (will include an `instagram_handle` column)

## Setup

```bash
pip install -r requirements.txt
cp .env.example .env
# then edit .env and add YOUTUBE_API_KEY (Google Cloud Console -> YouTube Data API v3)
```

## Run

```bash
python main.py
```

This writes:
- `data/prospects_raw.json` — all candidates found this run, deduped against `sent_prospects.csv`
- `data/prospects_scored.csv` — qualified prospects (icp_score >= 60), sorted highest first, capped at 100

And prints a daily summary (total scraped, total qualified, segment split, any errors/gaps).

## Notes on quota and rate limits

YouTube's `search.list` costs 100 quota units per call against a default
daily quota of 10,000 units — 14 keyword searches at one page each is
~1,400 units, well within quota unless you raise `per_keyword_results` in
`discover_channels()` past one page. The module fails gracefully (logs and
skips) on 403/quota errors rather than retrying in a loop.

## Lead filter (client-provided, 2026-08-08)

**Niches** (equal priority, MMO/bizop only): dropshipping/FBA/ecom, trading/
investing, SMMA/agency, affiliate marketing, freelance, UGC, YouTube
automation, TikTok Shop, AI automation/agency, real estate/Airbnb, general
"make money online." Configured in `config.KEYWORD_NICHE_MAP` /
`config.NICHE_KEYWORDS`.

**Hard filters, applied before scoring** (`icp_scoring.disqualify_reason`):
- No contact link at all — checks email, Instagram handle/mention, and any
  external link found in the bio/description **and recent video descriptions**
  (channel-level description alone missed ~45% of real contact info in testing)
- Meme/fan/aggregator/corporate-brand account (`MEME_FAN_KEYWORDS`) — also
  catches negated coach claims ("I am NOT a coach") and nonprofit/industry
  bodies (e.g. a coaching federation) that aren't an individual's offer
- Exam-prep coaching (`EXAM_PREP_DISQUALIFY_KEYWORDS`) — "UGC" collides with
  India's University Grants Commission NET exam; this filters that out
- Recruiting/staffing/marketplace business (`RECRUITING_STAFFING_DISQUALIFY_KEYWORDS`)
  — insurance-agent recruiting, staffing agencies, freelance marketplaces
- Inactive 30+ days
- Subscriber count outside range — 1K–200K (`config.YOUTUBE_FOLLOWER_RANGE`)

Already-contacted prospects are removed earlier, by `dedupe.py` against
`sent_prospects.csv` (keyed on platform + handle).

**Scoring rubric (100 pts, drop under 60)**:
| Component | Points | Basis |
|---|---|---|
| Offer clarity | 25 | keyword hits: program/application/price/clients/booking, etc. |
| Niche match | 15 | description confirms one of the 9 niches above |
| Posting consistency | 15 | full marks if active in last 14 days, partial 8-30 days |
| Engagement rate | 15 | (likes+comments)/views across last 10 uploads |
| In-range follower/sub count | 20 | flat — guaranteed by the hard filter above |
| Contactable | 10 | email or Instagram mention found, or link_in_bio actually resolves (HEAD/GET check) |

**Segment**: `established` (book-a-call funnel) if explicit pricing/
testimonial language, a scale/credibility claim ("100,000+ traders trained"),
"apply now," or a booking link (Calendly/cal.com/"book"/"apply" in the URL)
is present; otherwise `audience_only` (webinar funnel).

Tune keyword lists and thresholds in `config.py`.

## Scheduling (when ready to automate)

This machine is Windows, not Linux, so the original cron-based spec needs
to run via **Task Scheduler** instead:

```powershell
schtasks /create /tn "DarkHorseOutreachEngine" /tr "python C:\path\to\outreach-engine\main.py" /sc daily /st 07:00
```

Recommend running manually and spot-checking scoring quality for at least
a week before turning on any schedule — ICP scoring and personalization
are the two things most likely to drift, per the original spec.
