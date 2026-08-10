"""Brand constants and content for generated landing pages.

Values marked REPLACE_ME are real assets that don't exist yet (the actual
VSL video, Calendly link, low-ticket offer). Pages render with visible
placeholders for these rather than fabricated content — swap them here
once you have the real thing, no template changes needed.
"""

# --- Visual identity ---
BG_COLOR = "#0a0a0a"
ACCENT = "#A020F0"  # purple accent — replaces the old gold everywhere
ACCENT_RGB = "160, 32, 240"  # same color as ACCENT, for rgba() glow/tint effects
WHITE = "#F5F5F0"
MUTED = WHITE  # was grey — client wants all text white now
# Headlines: Inter Tight ExtraBold. Body/general: Inter.
HEADLINE_FONT = "'Inter Tight', -apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"
HEADLINE_WEIGHT = 800  # ExtraBold
BODY_FONT = "'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"
GOOGLE_FONTS_LINK = (
    "https://fonts.googleapis.com/css2?"
    "family=Inter:wght@400;500;700;900&family=Inter+Tight:wght@700;800&display=swap"
)

BRAND_LOGO_TEXT = "Dark Horse Marketing"

# --- Real assets: fill these in ---
CALENDLY_URL = "https://calendly.com/sebasbradley/1-on-1-business-audit-call"
# Typeform used on the free "application-example" resource page's Step 2.
APPLICATION_TYPEFORM_ID = "01KZKE8RH2RFN1CJ2MHH67M4JD"

# --- Proof/authority stat (your one live case study) ---
# Update this as new results come in — every generated page pulls from here,
# so this is the single place to change when there's a bigger number to use.
PROOF_RESULT_STAT = "$25k+"
PROOF_CONTEXT = "with just 4,000 Instagram followers"
PROOF_MECHANISM = "an organic webinar funneling straight into this exact book-a-call system"
PROOF_SUBHEAD = "We generated Mike Wicks $25K in 10 days with an organic launch and book-a-call VSL funnel."

# --- Case study card (shown in "Clients Are Winning" section) ---
# One entry per live result. Add more as they come in.
CASE_STUDIES = [
    {
        "client_name": "Mike Wicks (@mbxwicks)",
        "result_badge": "Generated $25k+",
        "description": "An organic waitlist launch through a book-a-call funnel for his high ticket offer "
                        "(first time selling high ticket) where we sold 2.5-3.5k ticket prices",
        "video_embed_url": "",  # optional — leave blank to skip the video, show text-only card
        "avatar_url": "../assets/mike-wicks.jpg",
        "proof_images": [
            "../assets/mike-dashboard.png",     # Dark Horse client-tracking dashboard
            "../assets/mbx-whop-revenue.jpg",   # Whop analytics — gross revenue/ARR
            "../assets/mbx-client-chat.jpg",    # Client conversation
        ],
    },
]

# --- Process explainer (the 6-step engagement, replaces old "Offer First Framework") ---
PROCESS_HEADLINE = "How This Works"
PROCESS_SUMMARY = "The full process from first look at your business to a fully staffed, running sales system — built around your real offer."
PROCESS_STEPS = [
    {"n": "01", "title": "Market Research & ICP Analysis", "desc": "We identify exactly who your dream client is, what they're struggling with, and the language they use to describe it."},
    {"n": "02", "title": "Offer Creation & Positioning", "desc": "We build your offer statement and positioning so it's impossible to ignore and speaks directly to your buyer's deepest pain."},
    {"n": "03", "title": "Sales Funnel Build", "desc": "We build every landing page, opt-in page, and post-booking page — engineered to turn warm traffic into booked calls."},
    {"n": "04", "title": "Email & Automation Systems", "desc": "We build multi-step email sequences and automations so follow-up happens without you lifting a finger."},
    {"n": "05", "title": "Sales Team Recruitment & Management", "desc": "We recruit, train, and manage a closer/setter team running on a proven script and objection-handling structure."},
    {"n": "06", "title": "Content + Media Buying Strategy", "desc": "We map content pillars and direction for IG and YouTube and script the sales assets that carry the funnel's weight, with paid ads available as an optional layer to scale traffic once organic is dialed in."},
    {"n": "07", "title": "Backend Systems Implementation", "desc": "We build your CRM, pipelines, and follow-up systems so no lead ever falls through the cracks."},
    {"n": "08", "title": "Performance Monitoring & Optimization", "desc": "We track calls booked, show rate, revenue, and cash collected — and optimize based on what the data shows."},
]

# --- Value stack comparison: what they got free today vs. the full paid engagement ---
# The left side is generated automatically from the free deliverables.
# The right side is the real offer sheet.
FULL_SERVICE_DELIVERABLES = {
    "Market Research & ICP Analysis": [
        "Identifying what your audience wants to buy and the language they use to describe it",
        "ICP / dream follower analysis — pinpointing exactly who your dream client is, what they're struggling with, and why they're the right person to sell to",
    ],
    "Irresistible Offer Creation & Positioning": [
        "Full offer statement built in the \"I help X do Y without Z in X days\" framework, crafted to resonate immediately with your dream client",
        "Positioning refined so your offer stands out in a crowded market and speaks directly to your buyer's deepest pain",
        "Conditional guarantee that makes the offer a no-brainer",
        "Media buying handled",
    ],
    "Complete Sales Funnel Creation": [
        "Full funnel build-out including landing pages, opt-in pages, and post-booking pages",
        "Each step engineered to reduce drop-off and push qualified prospects toward the next action",
        "Book-a-call funnel",
    ],
    "VSL Script & Production (optional)": [
        "Full VSL script written to move cold and warm traffic toward booking",
        "Production support and guidance to ensure the final video matches your brand's quality bar",
    ],
    "Email Sequences & Automation Systems": [
        "Multi-step email sequences written in your brand voice to move leads from curious to committed",
        "Automation systems built so follow-up happens without you lifting a finger",
        "Full sales team server built with automations",
    ],
    "Sales Team Management + Recruitment": [
        "Full sales script built and documented so every call runs on a proven structure",
        "Objection-handling training covering the most common stalls — timing, money, trust",
        "Closer and setter recruitment support with role-specific SOPs built and documented",
        "Onboarding and training systems so your team operates at a high level from their first call",
        "Setter 5% / Closer 10%",
        "Until the team is fully ramped up and onboarded, Sebastian can close/set personally",
    ],
    "Content + Media Buying Strategy": [
        "Content pillars and topic direction for IG and YouTube mapped to your ICP's pain points and language",
        "Overall content strategy so posting stays purposeful and aligned with the funnel — not scripting every reel or video",
        "Full scripting on key sales assets (VSL, hooks/CTAs for funnel-driving pieces) where conversion is on the line",
        "Ongoing feedback on what's converting so you know what to double down on",
        "Media buying support available as an optional layer to scale traffic once organic is dialed in",
    ],
    "Backend Systems Implementation": [
        "CRM setup, pipeline configuration, and automation workflows built end-to-end",
        "Phone, calendar, and follow-up systems integrated so no lead ever falls through the cracks",
    ],
    "Performance Monitoring & Optimization": [
        "Tracking across calls booked, conversations, show rate, revenue, cash collected, etc.",
        "Data reviewed regularly to surface what's working, what isn't, and what to fix next",
    ],
}

# --- FAQ video script templates (shown on the confirmation page) ---
# Genericized from a real client's script set, with the two questions that
# were specific to that client's niche (signal groups, "ICT"/smart-money
# terminology) removed entirely — not applicable outside trading.
# {niche} is substituted with the prospect's own niche at render time.
# Bracketed [placeholders] mark facts only the prospect knows (their own
# story, numbers, framework name) — never fabricated on their behalf.
FAQ_SCRIPT_TEMPLATES = [
    {
        "question": "How do I know your results are actually real?",
        "open": "A lot of people ask me this, and honestly — I'd ask the same thing. This industry is flooded with fake screenshots and inflated claims.",
        "answer": "So here's what's real: [describe your actual proof — verified results, a community people can see into, screen recordings, before/afters]. These aren't cherry-picked wins — [say where people can go verify it themselves, warts and all]. When you can show your work happening in real time, people know fast whether you're the real deal.",
    },
    {
        "question": "What makes you different from other {niche} coaches?",
        "open": "A lot of people teaching {niche} have never actually been at the bottom with it. I have.",
        "answer": "[Share your own struggle before you figured this out — what you lost, how long it took, what finally changed]. I'm not teaching from a textbook or repeating someone else's framework — I built this after actually living the struggle most of my students are still in right now. So when I tell you what it takes to get through it, it's because I've done it myself.",
    },
    {
        "question": "I've tried other {niche} strategies before, why would this be different?",
        "open": "If you've already spent money on something that didn't work, I get the hesitation. I've been there too.",
        "answer": "Most people bounce from method to method because they were never taught the full picture — just one tactic by itself, no system behind it. [Describe what actually changed things for you — the shift from scattered tactics to one repeatable framework]. That's the whole reason I built [your framework/method name] — one repeatable process, not just another thing to add to the pile.",
    },
    {
        "question": "Will this actually work for me?",
        "open": "This is the question underneath every other question, so let's just address it directly.",
        "answer": "Every person's story is a little different, but the reason people stay stuck is almost always the same — [name the common failure pattern in your niche]. That's not a 'you' problem, it's the default for basically everyone who hasn't had structure built around them. [Share a real student/client result]. The common thread wasn't talent — it was finally having a system. If you're willing to actually follow it and take feedback, this works.",
    },
    {
        "question": "I know the basics but still can't stay consistent, is this for me?",
        "open": "This is probably the most important one, because this is exactly who I built this for.",
        "answer": "I'm not trying to teach complete beginners the basics of {niche}. If you already understand it but can't stay consistent, can't protect your progress, keep breaking your own rules — that's exactly who I want to help, because I used to be in the same position. [Share your own experience of knowing enough but lacking structure]. They needed a system that made it hard to break their own rules.",
    },
    {
        "question": "I don't have hours to spend on this every day, is this for me?",
        "open": "If you're picturing spending your whole day on this, that's not what this is, and honestly that's not even the smart way to do it.",
        "answer": "The more time you spend grinding without a system, the more room there is for burnout and mistakes. [Describe your own time-efficient approach — how many hours you actually spend and why]. Some of my members are working full-time jobs with families and still getting consistent results because the system doesn't require living at your desk.",
    },
]

# --- Team trust section ("Quick Bio") ---
TEAM_MEMBERS = [
    {
        "name": "Sebastian Bradley",
        "title": "CEO of Dark Horse Marketing",
        "avatar_url": "../assets/sebastian-bradley.jpg",
        "email": "sebas.bradleyy@gmail.com",
        "phone": "+1 757-318-8273",
        "instagram": "sebas.bradley",
        "youtube": "sebas.bradley",
    },
]
