"""ICP definitions, thresholds, and keyword lists for the outreach engine.

Scoring rubric, hard disqualifiers, and thresholds below reflect the
"UPDATED LEAD FILTER" provided directly by the client — not guessed.

Discovery is YouTube-only (official YouTube Data API v3, no cost, no ToS
gray area). Instagram is NOT a discovery source — there is no Apify/
Phantombuster/scraping dependency. Instagram handles are only ever
cross-reference enrichment: extracted from a qualified YouTube channel's
own description/video descriptions when a creator happens to mention one
(see link_extraction.py). Instagram-only accounts with no YouTube presence
are out of scope by design.

Page generation, deployment, and tracking are stubbed for a later phase
(see README.md).
"""

import os

# --- API credentials (env vars, never hardcoded) ---
YOUTUBE_API_KEY = os.environ.get("YOUTUBE_API_KEY")

# --- Google Sheets tracker (the real, pre-existing "Dark Horse Outreach
# Engine" sheet the client already works out of, shared with a service
# account so new batches can be appended directly — no CSV hand-off) ---
OUTREACH_SHEET_ID = os.environ.get("OUTREACH_SHEET_ID")
GOOGLE_SERVICE_ACCOUNT_PATH = os.environ.get("GOOGLE_SERVICE_ACCOUNT_PATH", "credentials/service_account.json")

# --- Search keywords -> niche label ---
# Each keyword is used as a YouTube search query; the mapped niche label
# is attached to any channel discovered via that keyword.
#
# Deliberately NOT keyed on "coach"/"coaching"/"mentor" (client direction,
# 2026-08-09, after reviewing batch 2): that phrasing was pulling in an
# unrepresentative slice of the niche — people who already brand themselves
# as coaches — and missing the much larger pool of personal-brand creators
# in the same business-opportunity niches (a dropshipper posting store/
# income results, a trader posting live trades, an agency owner posting
# client work) who have a real offer/funnel without ever using the word
# "coach." The OFFER_SIGNAL_KEYWORDS scoring below still requires an actual
# program/consulting/booking signal before anything qualifies — this just
# stops the search itself from pre-filtering down to self-described coaches.
KEYWORD_NICHE_MAP = {
    "dropshipping": "dropshipping_fba_ecom",
    "amazon fba": "dropshipping_fba_ecom",
    "ecommerce business": "dropshipping_fba_ecom",
    "day trading": "trading_investing",
    "forex trading": "trading_investing",
    "options trading": "trading_investing",
    "smma agency": "smma_agency",
    "marketing agency owner": "smma_agency",
    "affiliate marketing": "affiliate",
    "freelancing online": "freelance",
    "ugc creator": "ugc",
    "youtube automation": "youtube_automation",
    "tiktok shop": "tiktok_shop",
    "make money online": "mmo_general",
    "online business owner": "mmo_general",
    # Added client direction, 2026-08-10 — wider net, some deliberately
    # broad/single-word (business, AI, service, agency, trading). These
    # will pull a lot more raw volume per keyword than the phrase-based
    # ones above, which means more per-channel API calls (the rate-limit
    # bottleneck from tonight's run) and more noise for the other hard
    # filters to clear — that trade-off is intentional per "biz-op
    # creators are everywhere," not an oversight.
    "peptide": "dropshipping_fba_ecom",
    "amazon": "dropshipping_fba_ecom",
    "fba": "dropshipping_fba_ecom",
    "reselling": "dropshipping_fba_ecom",
    "flipping items": "dropshipping_fba_ecom",
    "business": "mmo_general",
    "high ticket sales": "mmo_general",
    "trading": "trading_investing",
    "service": "smma_agency",
    "agency": "smma_agency",
    "smm": "smma_agency",
    "ugc": "ugc",
    "ai": "ai_automation",
    "ai receptionist": "ai_automation",
    "investing": "trading_investing",
    "portfolio": "trading_investing",
    "stock investing": "trading_investing",
    "airbnb": "real_estate",
    "real estate": "real_estate",
}

# Human-readable labels for CSV output.
NICHE_DISPLAY_NAMES = {
    "dropshipping_fba_ecom": "Dropshipping/FBA/Ecom",
    "trading_investing": "Trading/Investing",
    "smma_agency": "SMMA/Agency",
    "affiliate": "Affiliate Marketing",
    "freelance": "Freelance",
    "ugc": "UGC",
    "youtube_automation": "YouTube Automation",
    "tiktok_shop": "TikTok Shop",
    "mmo_general": "Make Money Online (general)",
    "ai_automation": "AI Automation/Agency",
    "real_estate": "Real Estate/Airbnb",
}

# Terms that confirm a channel actually belongs to one of the niches above
# (used for the 15-pt niche-match score, independent of which search
# keyword originally surfaced the channel).
NICHE_KEYWORDS = {
    "dropshipping_fba_ecom": ["dropship", "drop shipping", "fba", "amazon fba", "ecommerce", "e-commerce", "ecom", "peptide", "reselling", "flipping"],
    "trading_investing": ["trading", "trader", "investing", "investor", "forex", "day trading", "futures", "options trading", "portfolio", "stocks"],
    "smma_agency": ["smma", "agency", "marketing agency", "client acquisition", "social media marketing", "smm"],
    "affiliate": ["affiliate marketing", "affiliate"],
    "freelance": ["freelance", "freelancing", "freelancer"],
    "ugc": ["ugc", "user generated content", "content creator for brands"],
    "youtube_automation": ["youtube automation", "faceless youtube", "automated channel"],
    "tiktok_shop": ["tiktok shop", "tik tok shop"],
    "mmo_general": ["make money online", "online business", "side hustle", "high ticket sales", "high-ticket sales"],
    "ai_automation": ["ai automation", "ai agent", "ai receptionist", "ai agency", "voice ai", "automation agency"],
    "real_estate": ["real estate", "airbnb", "rental property", "short term rental", "str", "landlord"],
}
ALL_NICHE_KEYWORDS = sorted({kw for kws in NICHE_KEYWORDS.values() for kw in kws})

# --- Platform thresholds (hard filter, applied before scoring) ---
# Range widened (client direction, 2026-08-10, after reviewing batch-3
# discovery stats): the tier-1-country filter was already doing 30% of
# all cuts on its own, so the sub-count band didn't need to be narrow on
# top of that.
YOUTUBE_FOLLOWER_RANGE = (1_000, 200_000)

# A lead just outside the range by a small margin (client direction,
# 2026-08-10: "Day Trading with Matt" at 208K subs, 4% over the 200K
# ceiling) shouldn't be an auto-drop — a hard cliff at a round number
# doesn't reflect a real quality difference. 10% tolerance on both ends
# of YOUTUBE_FOLLOWER_RANGE; applies to every future run, not a one-off.
FOLLOWER_RANGE_TOLERANCE_PCT = 0.10

# Of the channel's 3 most recent uploads, at least one must have this many
# views — filters out inactive-in-spirit channels that still technically
# post (e.g. within MAX_DAYS_SINCE_UPLOAD) but whose audience has died off.
MIN_TOP3_VIDEO_VIEWS = 2_000

# --- ICP thresholds ---
MAX_DAYS_SINCE_UPLOAD = 30  # inactivity hard disqualifier
CONSISTENCY_ACTIVE_WINDOW_DAYS = 14  # full posting-consistency score inside this window
MIN_ICP_SCORE = 60
# Lowered from 60 (client direction, 2026-08-10): the deep-research step
# per lead — image analysis, WebFetch, writing 8 FAQ answers — is the real
# usage cost of a nightly run, not the raw discovery API calls. A smaller
# nightly cap means each automated run reliably finishes inside the
# account's Claude Code usage limits instead of getting cut off mid-run.
MAX_PROSPECTS_PER_DAY = 20

# --- Tier-1-market filter (client direction, 2026-08-09): the offer is
# priced/sold in USD to individuals who can afford a US-style high-ticket
# engagement, so leads are restricted to Tier 1 English-speaking markets.
# Applied two ways since YouTube's `snippet.country` is often unset:
# (1) hard filter on the declared channel country when present, (2) a
# keyword fallback on channel text for strong regional signals when the
# channel didn't declare a country (e.g. currency symbols, local-market
# terms seen in practice: Indian MSME/Crore, Nigerian Naira, Filipino OFW).
TIER_1_COUNTRY_CODES = {"US", "CA", "GB", "AU", "NZ", "IE"}
REGIONAL_DISQUALIFY_KEYWORDS = [
    "msme", "crore", "lakh", "₹", "gst", "naira", "₦", "ofw",
    "overseas filipino worker", "peso", "₱",
]

# --- English-language-channel filter (client direction, 2026-08-09) ---
# Non-Latin scripts are a precise, dependency-free signal that a channel
# isn't English-language (catches Tamil/Hindi/Arabic/Chinese/Russian/
# Korean/Japanese etc. outright). Latin-script-but-non-English channels
# (Spanish, Portuguese, Tagalog...) are caught separately by a low
# English-stopword-density check on the description.
NON_LATIN_SCRIPT_PATTERN = (
    r"[ऀ-ॿ"  # Devanagari (Hindi, Marathi...)
    r"஀-௿"   # Tamil
    r"؀-ۿ"   # Arabic
    r"Ѐ-ӿ"   # Cyrillic
    r"一-鿿"   # CJK
    r"぀-ヿ"   # Japanese Hiragana/Katakana
    r"가-힯"   # Korean Hangul
    r"]"
)
ENGLISH_STOPWORDS = [
    " the ", " and ", " you ", " your ", " this ", " to ", " is ", " in ",
    " for ", " with ", " on ", " of ", " that ", " it ", " i ", " my ",
]
MIN_ENGLISH_STOPWORD_HITS = 2  # below this (on a description of any real length) -> likely non-English

# --- Face-on-camera filter (client direction, 2026-08-09) ---
# The lead's own channel must show a real, identifiable person on camera —
# a faceless/anonymous/logo-only brand doesn't build the same personal
# trust a book-a-call funnel relies on. This keyword list only catches
# channels that explicitly self-describe as faceless (a common phrase in
# the youtube_automation niche specifically, e.g. "faceless channel",
# "faceless youtube"). It is NOT a substitute for actually looking: whether
# a channel shows its owner's face can't be determined from API metadata
# alone, so the per-lead deep-research step (see
# workflow_deep_lead_research_first memory) must visually check the
# channel's avatar and recent video thumbnails and disqualify there if the
# owner doesn't appear on camera, even when no keyword below matches.
FACELESS_DISQUALIFY_KEYWORDS = [
    "faceless channel", "faceless youtube", "faceless content",
    "no camera needed", "without showing your face", "without showing my face",
    "text-to-speech channel", "ai voice channel", "logo channel",
]

# --- Offer-clarity signal keywords (25 pts): program/application/price/clients/booking ---
OFFER_SIGNAL_KEYWORDS = [
    "program", "application", "apply", "apply now", "price", "pricing",
    "clients", "client results", "coaching", "coach", "mentorship", "mentor",
    "course", "1-on-1", "1:1", "book a call", "book now", "schedule a call",
    "students", "academy", "mastermind", "consulting", "training", "masterclass",
]

# --- "Established" segment signals: explicit pricing / testimonials / apply-now / sales page ---
ESTABLISHED_SIGNAL_KEYWORDS = [
    "case study", "case studies", "testimonial", "testimonials", "results",
    "sales page", "checkout", "$", "per month", "/mo", "6-figure", "6 figure",
    "7-figure", "7 figure", "high ticket", "high-ticket", "proven system",
    "done for you", "done-for-you", "apply now",
]
# Link-based established signals (booking/application links), checked against link_in_bio.
ESTABLISHED_LINK_TERMS = ["calendly", "cal.com", "book", "apply"]

# Scale/credibility claims (e.g. "100,000+ traders across 50+ countries")
# that signal an established business even without explicit pricing language.
ESTABLISHED_SCALE_PATTERN = r"\d[\d,]{2,}\+?\s*(students|traders|clients|customers|members|graduates)"

# --- Meme/fan/aggregator/corporate-brand disqualifier terms ---
# Corporate/sponsored channels (e.g. "Schwab sponsors this page but isn't
# affiliated with...") aren't an individual's offer either, even though
# they can contain "coach"/"coaching" language.
MEME_FAN_KEYWORDS = [
    "fan page", "fan account", "fanpage", "meme page", "memes", "compilation",
    "edits page", "edit page", "parody", "not affiliated", "isn't affiliated",
    "is not affiliated", "highlights", "sponsors this page", "official channel of",
    "coaching federation", "professional association of", "i am not a coach",
    "i'm not a coach", "not a coach and",
]

# "UGC" collides with University Grants Commission exam-prep coaching (India),
# which has nothing to do with the User-Generated-Content creator niche.
EXAM_PREP_DISQUALIFY_KEYWORDS = [
    "ugc net", "university grants commission", "csir net", "nta ugc",
    "entrance exam", "exam prep",
]

# Insurance/MLM recruiting and staffing/marketplace businesses aren't
# biz-op coaches selling a program — they're hiring funnels or platforms.
RECRUITING_STAFFING_DISQUALIFY_KEYWORDS = [
    "now hiring", "insurance agent", "insurance agents", "recruiting agents",
    "join our team", "workforce solutions", "staffing agency",
    "staffing solutions", "hiring now", "job opportunity", "job opportunities",
    "marketplace connecting", "freelancing marketplace",
]

# --- Link patterns worth extracting from descriptions ---
LINK_PATTERNS = {
    "calendly": r"calendly\.com/\S+",
    "linktree": r"linktr\.ee/\S+",
    "instagram": r"instagram\.com/([A-Za-z0-9_.]+)",
    "generic_url": r"https?://\S+",
    "email": r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}",
}

# Fallback for creators who list a bare @handle instead of a full instagram.com
# URL (e.g. "IG: @traderjoe", "Insta - @name"). Only used if the full-URL
# pattern above finds nothing.
INSTAGRAM_HANDLE_FALLBACK_PATTERN = r"(?:instagram|insta|ig)\s*[:\-]?\s*@([A-Za-z0-9_.]{2,30})"

# --- File paths ---
DATA_DIR = os.path.join(os.path.dirname(__file__), "data")
PROSPECTS_RAW_PATH = os.path.join(DATA_DIR, "prospects_raw.json")
PROSPECTS_SCORED_PATH = os.path.join(DATA_DIR, "prospects_scored.csv")
PROSPECTS_SCORED_JSON_PATH = os.path.join(DATA_DIR, "prospects_scored.json")
SENT_PROSPECTS_PATH = os.path.join(DATA_DIR, "sent_prospects.csv")
OUTREACH_TRACKER_PATH = os.path.join(DATA_DIR, "outreach_tracker.csv")

OUTPUT_PAGES_DIR = os.path.join(os.path.dirname(__file__), "outputs", "pages")

# Live Vercel deployment domain the outputs/pages/ folder is pushed to —
# the tracker's "Live Funnel URL" column needs the real clickable URL,
# not a local-relative path.
DEPLOYED_PAGES_BASE_URL = "https://dark-horse-marketing.vercel.app"

LOG_DIR = os.path.join(os.path.dirname(__file__), "logs")
