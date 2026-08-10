"""Niche-templated ICP analysis content.

This is honest about what it is: a per-niche pain-point template combined
with the prospect's own real stats (followers, engagement, posting
cadence, segment). It is not a bespoke human research document — there
isn't enough per-person data from a YouTube scrape to support that. Treat
it as a strong first draft a copywriter tightens, not a finished deep-dive.

Headline fields below are calibrated per niche to that niche's real
awareness level, not a one-size-fits-all formula:

- "problem_aware" niches: the audience knows the pain (they hate the grind,
  want out) but doesn't know specific mechanisms/frameworks yet — most of
  these YouTube audiences are aspiring beginners watching someone else's
  journey, not practitioners. Headline format is fixed: "Stop Trading Your
  Time For A Paycheck - See How Beginners Are Earning {headline_earning}
  {headline_mechanism}." The pain clause stays the same across every
  problem-aware niche (it's the one thing they all share); only the earning
  amount and the mechanism/niche activity change. headline_mechanism must
  read as a flowing continuation of "...Earning $X A Month ___" (a gerund
  phrase, no parentheses) and should be as specific as real knowledge of
  the niche allows — e.g. "Landing Their First AI Automation Client" beats
  "Signing Their First Agency Client" when the prospect's actual business
  is confirmed to be AI-focused. Per-prospect overrides (when we know a
  specific prospect's real angle) go in prospects_scored.json under
  "headline_mechanism_override", not here.
- "solution_aware" niches: the audience is already practicing and fluent in
  the niche's own jargon (e.g. retail traders already know terms like
  "ICT concepts" or specific strategies). Headlines can name an actual
  mechanism/framework since that audience has the context to appreciate it.

"process_action" is a separate field for the confirmation page's Process
section, not a re-derivation of headline_mechanism. headline_mechanism is a
gerund phrase built to follow "...Earning $X A Month ___" (third person,
e.g. "Landing Their First AI Automation Clients"); process_action is a
second-person imperative phrase built to follow "Learn Exactly How To ___"
(e.g. "Land Your First AI Automation Clients"). Reusing headline_mechanism
directly in that context produces broken grammar ("Learn Exactly How To
Landing Their First..."), so it needs its own value even though it
describes the same underlying mechanism. Per-prospect overrides go in
prospects_scored.json under "process_action_override".
"""

NICHE_ICP_CONTENT = {
    "dropshipping_fba_ecom": {
        "who": "Aspiring ecom sellers who've watched dozens of 'find a winning product' videos but haven't cracked $10K/month consistently.",
        "pain_points": [
            "Chasing the next 'winning product' instead of fixing a weak offer/margin structure",
            "Ad spend that spikes and dies with the algorithm, no repeatable system underneath it",
            "Overwhelmed by tool stacks (Shopify, ad platforms, fulfillment) with no clear sequence to follow",
        ],
        "stuck_point": "They know how to run ads, but their store's actual offer (bundle, guarantee, upsell structure) isn't dialed in, so every win feels like luck.",
        "awareness_level": "problem_aware",
        "headline_earning": "$10K A Month",
        "headline_mechanism": "Running Their Own Online Store",
        "process_action": "Run Your Own Online Store",
    },
    "trading_investing": {
        "who": "Retail traders burned by inconsistent strategies, looking for a mentor who can show a repeatable process, not just highlight-reel wins.",
        "pain_points": [
            "Strategy-hopping after every losing streak instead of mastering one system",
            "Emotional/undisciplined execution despite understanding the technical analysis",
            "Skeptical of \"gurus\" after being burned by signal groups or unrealistic promises",
        ],
        "stuck_point": "They trust the trader's track record, but don't yet trust that THEY personally can replicate it. The offer needs to sell the system, not just the results.",
        "awareness_level": "solution_aware",
        "headline_pain": "Jumping Between Strategies After Every Loss",
        "headline_mechanism": "Start Trading With One System That Actually Sticks",
        "headline_timeframe": "30 Days",
        "process_action": "Trade With One System That Actually Sticks",
    },
    "smma_agency": {
        "who": "Agency owners or aspiring agency owners stuck between $0-10K/month, unclear on niche or fulfillment.",
        "pain_points": [
            "Generic outreach that gets ignored because the offer isn't specific to one niche",
            "Client churn because results take too long to show or aren't clearly reported",
            "Founder doing all the fulfillment personally, no systemized delivery",
        ],
        "stuck_point": "They can get on calls, but the actual offer (scope, guarantee, pricing) isn't tight enough to close consistently.",
        "awareness_level": "problem_aware",
        "headline_earning": "$10K A Month",
        "headline_mechanism": "Signing Their First Agency Clients",
        "process_action": "Land Your First Agency Clients",
    },
    "affiliate": {
        "who": "Content creators who've generated some affiliate income but treat it as a side hustle, not a repeatable business.",
        "pain_points": [
            "Income tied entirely to platform algorithm changes and seasonal traffic",
            "No email list or owned audience, fully dependent on the next viral post",
            "Promoting whatever pays best rather than what compounds a real audience",
        ],
        "stuck_point": "They have real reach, but no offer or funnel exists to turn that reach into anything better than one-off commissions.",
        "awareness_level": "problem_aware",
        "headline_earning": "$10K A Month",
        "headline_mechanism": "Promoting One Affiliate Offer",
        "process_action": "Promote One Affiliate Offer",
    },
    "freelance": {
        "who": "Freelancers who've escaped the job market but are capped by trading hours for dollars, one client at a time.",
        "pain_points": [
            "Feast-or-famine client pipeline with no consistent lead source",
            "Underpricing out of fear of losing clients",
            "No productized offer, every project is scoped from scratch",
        ],
        "stuck_point": "They have proven skill, but nothing packaged into a sellable, repeatable offer beyond 1:1 hours.",
        "awareness_level": "problem_aware",
        "headline_earning": "$10K A Month",
        "headline_mechanism": "Closing One Retainer Client",
        "process_action": "Close Your First Retainer Client",
    },
    "ugc": {
        "who": "UGC creators fielding brand deals inconsistently, wanting to turn content skill into a coaching/agency income stream.",
        "pain_points": [
            "Brand deal income is inconsistent and rate-negotiation heavy",
            "No system for teaching what they know beyond one-off DMs",
            "Audience trusts them, but there's no clear next step for people who want to learn from them",
        ],
        "stuck_point": "They're a proven practitioner without a packaged way to monetize the expertise itself.",
        "awareness_level": "problem_aware",
        "headline_earning": "$10K A Month",
        "headline_mechanism": "Off Brand Deals Alone",
        "process_action": "Land Consistent Brand Deals",
    },
    "youtube_automation": {
        "who": "Creators running faceless YouTube channels, looking to teach the system once they've proven it works.",
        "pain_points": [
            "Income concentrated in ad revenue, which is volatile and platform-dependent",
            "Managing multiple channels alone with no delegation system",
            "Audience asking 'how do I do this too' with no structured way to answer at scale",
        ],
        "stuck_point": "They have a working system, but haven't packaged it into a sellable program with clear outcomes.",
        "awareness_level": "problem_aware",
        "headline_earning": "$10K A Month",
        "headline_mechanism": "Running One Faceless YouTube Channel",
        "process_action": "Run Your Own Faceless YouTube Channel",
    },
    "tiktok_shop": {
        "who": "Creators/sellers riding TikTok Shop's growth wanting to teach the playbook before the window closes.",
        "pain_points": [
            "Revenue tied to a single platform's algorithm and commission structure",
            "No clear framework yet for teaching what's working, just 'watch what I do'",
            "Competing with a flood of new creators copying the same tactics",
        ],
        "stuck_point": "They have real, recent proof, but the teaching offer isn't packaged while the opportunity is still hot.",
        "awareness_level": "problem_aware",
        "headline_earning": "$10K A Month",
        "headline_mechanism": "Running One TikTok Shop",
        "process_action": "Run Your Own TikTok Shop",
    },
    "mmo_general": {
        "who": "General 'make money online' audience, skeptical from years of hype, looking for someone who'll show the mechanism, not just the result.",
        "pain_points": [
            "Audience fatigue/skepticism toward anything that sounds like another guru pitch",
            "No single clear offer, content covers too many methods to build trust in one path",
            "Low conversion because the audience doesn't know what to buy or why",
        ],
        "stuck_point": "Broad appeal is actually working against them. The audience needs one specific, credible offer, not general inspiration.",
        "awareness_level": "problem_aware",
        "headline_earning": "5 Figures A Month",
        "headline_mechanism": "Online",
        "process_action": "Build One Income Stream Online",
    },
}

# --- Deep ICP research, for the accordion-format ICP Avatar Research page ---
# Grouped into 7 categories every time: WHO THEY ARE (demographics/life),
# WHAT THEY FEEL (emotional/psychological), WHAT THEY SAY (language
# patterns), WHAT THEY DO (behaviors/actions), HOW THEY THINK
# (objections/resistance), WHY THEY'LL REGISTER (trigger/urgency events),
# HOW THEY'LL ENGAGE (coachability/program fit). Same honesty disclaimer as
# the rest of this file applies here even more: this is plausible,
# niche-grounded market research a copywriter should sharpen with real
# survey/interview data, not verified fact about any specific prospect's
# actual audience — real per-prospect research (see prospects_scored.json's
# "icp_research" override) should always take priority over this when it
# exists.
ICP_RESEARCH = {
    "dropshipping_fba_ecom": {
        "personal_demographics": [
            "Age range: 20-32, skews male, active on Discord and YouTube",
            "Location: US, UK, Canada, Australia, drawn to location-independent income",
        ],
        "financial_profile": [
            "Store revenue: Inconsistent, spikes on good ad days then drops to near zero",
            "Ad budget: Reinvests most profit into testing new products and creatives",
        ],
        "where_they_work": [
            "Work environment: Bedroom or dorm-room setup, laptop and phone based",
            "Hours worked: Nights and weekends around school or a job, 15-25 hours/week",
        ],
        "media_consumption": [
            "Platforms: YouTube long-form breakdowns, TikTok ecom creators, ecom Discord servers",
            "Trusted voices: Other store owners with visible Shopify revenue screenshots, not agencies",
        ],
        "identity_self_perception": [
            "Sees themselves as a future ecom entrepreneur, still proving it to themselves",
        ],
        "current_emotional_state": [
            "Discouraged after killing a few products with no clear reason why",
        ],
        "pain_points_frustrations": [
            "Chasing the next 'winning product' instead of fixing a weak offer/margin structure",
            "Ad spend that spikes and dies with the algorithm, no repeatable system underneath it",
        ],
        "desires_aspirations": [
            "One store that's actually profitable and repeatable, not a lucky spike",
            "A real process for picking and validating products, not guessing",
        ],
        "beliefs_assumptions": [
            "Believes success comes down to finding the right product, not the offer around it",
        ],
        "problem_language": [
            "'My ads aren't converting' / 'I can't find a winning product'",
        ],
        "desire_language": [
            "'I just want one store that actually works'",
        ],
        "objection_language": [
            "'I've already tried dropshipping and it didn't work for me'",
        ],
        "challenge_specific_language": [
            "'Is this going to be another generic course, or will it actually show me step by step'",
        ],
        "current_actions": [
            "Watching product research videos, testing 1-2 products at a time",
        ],
        "decision_making_patterns": [
            "Convinced by visible, verifiable revenue proof over polished sales pages",
        ],
        "learning_implementation": [
            "Implements same day if the steps are simple and visual",
        ],
        "online_behavior": [
            "Active in ecom Discords and YouTube comment sections asking for feedback",
        ],
        "challenge_specific_objections": [
            "'I don't have much ad budget to test with' / 'What if I pick the wrong product again'",
        ],
        "trigger_events": [
            "A product they tested just failed and they're looking for what to do differently",
        ],
        "urgency_drivers": [
            "Feels behind peers already running profitable stores",
        ],
        "registration_triggers": [
            "Seeing the exact process laid out, not just 'mindset' talk",
        ],
        "coachability_assessment": [
            "6/10, wants a system but is skeptical after past letdowns",
        ],
        "action_orientation_assessment": [
            "7/10, will launch fast once they trust the process",
        ],
        "time_availability_assessment": [
            "15-25 hours/week, mostly evenings and weekends",
        ],
        "learning_style": [
            "Short, visual, screen-recorded walkthroughs over long lectures",
        ],
        "commitment_level": [
            "Moderate, needs an early win to stay engaged past the first few weeks",
        ],
        "show_up_likelihood": [
            "High if the call is framed around their specific store, not a generic pitch",
        ],
    },
    "trading_investing": {
        "personal_demographics": [
            "Age range: 24-38, mostly male, active in trading Discords and prop firm communities",
            "Location: Global, heavily represented in US, UK, MENA, and Southeast Asia",
        ],
        "financial_profile": [
            "Current employment: Corporate professionals, small business owners, tech workers",
            "Income from work: $6,000-$20,000+/month from primary career",
        ],
        "where_they_work": [
            "Work environment: Full-time job or business, trades around it, not yet full-time",
            "Hours worked: 40-50+ hours/week at their primary career",
        ],
        "media_consumption": [
            "Platforms: YouTube chart breakdowns, X/Twitter trading spaces, prop firm Discords",
            "Trusted voices: Traders who show real, verifiable payout screenshots, not just win highlights",
        ],
        "identity_self_perception": [
            "Sees trading as a serious skill to master, not gambling, even when results say otherwise",
        ],
        "current_emotional_state": [
            "Frustrated at blowing accounts despite understanding the technical analysis",
        ],
        "pain_points_frustrations": [
            "Strategy-hopping after every losing streak instead of mastering one system",
            "Emotional/undisciplined execution despite understanding the technical analysis",
        ],
        "desires_aspirations": [
            "Consistent, repeatable payouts, not one lucky trade",
            "To finally trust their own execution under pressure",
        ],
        "beliefs_assumptions": [
            "Believes the right strategy alone will fix inconsistent results",
        ],
        "problem_language": [
            "'I keep blowing my funded accounts' / 'I know the setup but still lose'",
        ],
        "desire_language": [
            "'I just want consistent payouts' / 'I want to trust my own execution'",
        ],
        "objection_language": [
            "'I already know the technicals, why would this be different'",
        ],
        "challenge_specific_language": [
            "'Is this just another signal group in disguise'",
        ],
        "current_actions": [
            "Watching chart breakdowns, testing strategies on demo or small live accounts",
        ],
        "decision_making_patterns": [
            "Convinced by verifiable payout proof, not win-highlight reels",
        ],
        "learning_implementation": [
            "Applies new rules on the very next trading session",
        ],
        "online_behavior": [
            "Active in prop firm Discords and X trading spaces",
        ],
        "challenge_specific_objections": [
            "'I've been burned by signal groups before' / 'What makes this actually different'",
        ],
        "trigger_events": [
            "Just blew another funded account evaluation",
        ],
        "urgency_drivers": [
            "Losing money to a broken process every week they wait",
        ],
        "registration_triggers": [
            "A trader with a similar background replicating the result",
        ],
        "coachability_assessment": [
            "6/10, resistant to being told to change a system they've built themselves",
        ],
        "action_orientation_assessment": [
            "8/10, will implement fast once they trust the framework",
        ],
        "time_availability_assessment": [
            "Trades around a full-time job, evenings and market open windows",
        ],
        "learning_style": [
            "Live/recorded chart walkthroughs over written theory",
        ],
        "commitment_level": [
            "High once they see the system hold up across multiple trades, not just one",
        ],
        "show_up_likelihood": [
            "High if the call is framed as a real evaluation, not a sales pitch",
        ],
    },
    "smma_agency": {
        "personal_demographics": [
            "Age range: 22-34, active on X/Twitter agency spaces and Instagram Reels",
            "Location: Major US/UK cities plus remote-first international operators",
        ],
        "financial_profile": [
            "Agency revenue: $0-10K/month, inconsistent month to month",
            "Primary income source: The agency is the main hustle, sometimes paired with a day job",
        ],
        "where_they_work": [
            "Work environment: Home office, coworking space, or laptop-anywhere setup",
            "Hours worked: 50-70+ hours/week, mostly self-directed and unstructured",
        ],
        "media_consumption": [
            "Platforms: YouTube 'day in the life' breakdowns, Instagram Reels, X agency spaces",
            "Trusted voices: Other agency owners further along, not corporate marketing gurus",
        ],
        "identity_self_perception": [
            "Sees themselves as an entrepreneur, not an employee, even before the proof exists",
        ],
        "current_emotional_state": [
            "Frustrated at inconsistency despite putting in real, visible effort",
        ],
        "pain_points_frustrations": [
            "Generic outreach that gets ignored because the offer isn't specific to one niche",
            "Client churn because results take too long to show or aren't clearly reported",
        ],
        "desires_aspirations": [
            "A predictable, repeatable client acquisition system",
            "To stop doing all the fulfillment personally",
        ],
        "beliefs_assumptions": [
            "Believes more outreach volume fixes a weak offer",
        ],
        "problem_language": [
            "'My outreach gets ignored' / 'Clients keep churning on me'",
        ],
        "desire_language": [
            "'I want predictable clients' / 'I want off the fulfillment treadmill'",
        ],
        "objection_language": [
            "'I've already tried something like this, why would this be different'",
        ],
        "challenge_specific_language": [
            "'Is this just another generic SMMA course'",
        ],
        "current_actions": [
            "Sending cold outreach, doing all fulfillment personally",
        ],
        "decision_making_patterns": [
            "Convinced by a named, specific system over vague promises",
        ],
        "learning_implementation": [
            "Implements the same day on clear, concrete tasks",
        ],
        "online_behavior": [
            "Active in X agency spaces, follows other agency owners' journeys",
        ],
        "challenge_specific_objections": [
            "'I don't have time to rebuild my whole offer'",
        ],
        "trigger_events": [
            "Just lost a client to churn with no clear reason why",
        ],
        "urgency_drivers": [
            "Feels behind other agency owners already past $10K/month",
        ],
        "registration_triggers": [
            "Seeing a real system work for someone at their stage",
        ],
        "coachability_assessment": [
            "7/10, will follow a system if it's concrete and specific",
        ],
        "action_orientation_assessment": [
            "7/10, executes fast on clear tasks, stalls on ambiguous ones",
        ],
        "time_availability_assessment": [
            "Already spending 50+ hours in the business, needs efficiency not more hours",
        ],
        "learning_style": [
            "Short, tactical videos over long theory-heavy courses",
        ],
        "commitment_level": [
            "High if the first win comes fast, drops off if results take too long",
        ],
        "show_up_likelihood": [
            "High if the call is framed as diagnostic, not a pitch",
        ],
    },
    "affiliate": {
        "personal_demographics": [
            "Age range: 20-30, content-native, active across Instagram, TikTok, and YouTube",
            "Location: Global, wherever their audience platform of choice is strongest",
        ],
        "financial_profile": [
            "Affiliate income: Sporadic, some months strong on a viral post, others near zero",
            "Primary income source: Treated as a side hustle, not yet a full-time replacement",
        ],
        "where_they_work": [
            "Work environment: Phone-first, content created and managed from anywhere",
            "Hours worked: 10-20 hours/week around a job or school",
        ],
        "media_consumption": [
            "Platforms: Instagram, TikTok, YouTube Shorts, wherever their own following lives",
            "Trusted voices: Other creators who've turned content into a real, owned business",
        ],
        "identity_self_perception": [
            "Sees themselves as a content creator first, business owner second",
        ],
        "current_emotional_state": [
            "Anxious about being fully dependent on the next post performing",
        ],
        "pain_points_frustrations": [
            "Income tied entirely to platform algorithm changes and seasonal traffic",
            "No email list or owned audience, fully dependent on the next viral post",
        ],
        "desires_aspirations": [
            "One real, owned offer instead of chasing every affiliate program",
            "An audience they own, not one borrowed from a platform's algorithm",
        ],
        "beliefs_assumptions": [
            "Believes bigger reach automatically means bigger income",
        ],
        "problem_language": [
            "'My income depends on the algorithm' / 'One post pays, the next doesn't'",
        ],
        "desire_language": [
            "'I want one real offer' / 'I want an audience I actually own'",
        ],
        "objection_language": [
            "'My audience is small, will this even work for me'",
        ],
        "challenge_specific_language": [
            "'Is this just another affiliate program pitch'",
        ],
        "current_actions": [
            "Posting content, promoting whichever offer pays best that month",
        ],
        "decision_making_patterns": [
            "Convinced by creators with similar reach building something owned",
        ],
        "learning_implementation": [
            "Wants to test a new offer within the week",
        ],
        "online_behavior": [
            "Posts across Instagram, TikTok, YouTube Shorts daily",
        ],
        "challenge_specific_objections": [
            "'Switching models might kill the income I already have'",
        ],
        "trigger_events": [
            "Had another month of income swing wildly with no warning",
        ],
        "urgency_drivers": [
            "Watching platform algorithm changes threaten their main income source",
        ],
        "registration_triggers": [
            "Seeing a creator like them build something stable and owned",
        ],
        "coachability_assessment": [
            "7/10, open to structure if it doesn't feel like starting over",
        ],
        "action_orientation_assessment": [
            "6/10, comfortable posting, hesitant on anything that feels like 'selling'",
        ],
        "time_availability_assessment": [
            "10-20 hours/week, fit around content creation they're already doing",
        ],
        "learning_style": [
            "Quick, visual walkthroughs that fit into an existing content routine",
        ],
        "commitment_level": [
            "Moderate, needs to see the new model doesn't kill their existing income first",
        ],
        "show_up_likelihood": [
            "Moderate, may need a reminder given how phone-first their routine is",
        ],
    },
    "freelance": {
        "personal_demographics": [
            "Age range: 24-36, left or is leaving a traditional job for independence",
            "Location: Global, drawn to remote and location-independent work",
        ],
        "financial_profile": [
            "Freelance income: Feast-or-famine, strong months followed by dry spells",
            "Pricing: Often underpriced relative to skill out of fear of losing clients",
        ],
        "where_they_work": [
            "Work environment: Home office or co-working space, fully remote client relationships",
            "Hours worked: 40-55 hours/week, mostly billable-hours structured",
        ],
        "media_consumption": [
            "Platforms: LinkedIn, X/Twitter freelance spaces, YouTube business-of-freelancing content",
            "Trusted voices: Other freelancers who've moved from hourly to productized offers",
        ],
        "identity_self_perception": [
            "Proud of escaping a job, but privately unsure this is sustainable long-term",
        ],
        "current_emotional_state": [
            "Tired of the feast-or-famine cycle even when skill isn't the issue",
        ],
        "pain_points_frustrations": [
            "Feast-or-famine client pipeline with no consistent lead source",
            "Underpricing out of fear of losing clients",
        ],
        "desires_aspirations": [
            "A consistent lead source instead of relying on referrals alone",
            "One packaged, repeatable offer instead of custom scoping every project",
        ],
        "beliefs_assumptions": [
            "Believes raising prices or packaging will cost them clients",
        ],
        "problem_language": [
            "'My pipeline is feast or famine' / 'I'm scoping everything from scratch'",
        ],
        "desire_language": [
            "'I want consistent leads' / 'I want one packaged offer'",
        ],
        "objection_language": [
            "'My work is too custom to productize'",
        ],
        "challenge_specific_language": [
            "'Is this just another sales course for freelancers'",
        ],
        "current_actions": [
            "Pitching custom scopes project by project, relying on referrals",
        ],
        "decision_making_patterns": [
            "Convinced by freelancers with similar skill landing bigger retainers",
        ],
        "learning_implementation": [
            "Wants to pitch the new offer to their very next lead",
        ],
        "online_behavior": [
            "Active on LinkedIn and X freelance/business spaces",
        ],
        "challenge_specific_objections": [
            "'Packaging my service might make it feel less premium'",
        ],
        "trigger_events": [
            "Just underpriced another project and felt it afterward",
        ],
        "urgency_drivers": [
            "Another dry month with no pipeline in sight",
        ],
        "registration_triggers": [
            "Seeing the exact retainer structure that worked for someone similar",
        ],
        "coachability_assessment": [
            "7/10, receptive to structure around sales, less so around their craft",
        ],
        "action_orientation_assessment": [
            "7/10, will act quickly once the packaging is clear",
        ],
        "time_availability_assessment": [
            "Already billing 40+ hours, needs this to add revenue, not more hours",
        ],
        "learning_style": [
            "Practical templates and scripts over abstract business theory",
        ],
        "commitment_level": [
            "High once the first productized deal closes and proves the model",
        ],
        "show_up_likelihood": [
            "High, freelancers are used to keeping scheduled client calls",
        ],
    },
    "ugc": {
        "personal_demographics": [
            "Age range: 20-30, content-native, comfortable on camera",
            "Location: Global, works with brands remotely regardless of location",
        ],
        "financial_profile": [
            "Brand deal income: Inconsistent and rate-negotiation heavy, varies deal to deal",
            "Pricing confidence: Often unsure what to charge, anchors off other creators' public rates",
        ],
        "where_they_work": [
            "Work environment: Home content setup, films and edits independently",
            "Hours worked: 20-35 hours/week between filming, editing, and outreach",
        ],
        "media_consumption": [
            "Platforms: TikTok and Instagram for both their own content and brand deal sourcing",
            "Trusted voices: Other UGC creators who've built a coaching or agency income stream from it",
        ],
        "identity_self_perception": [
            "Sees themselves as a skilled creative, not yet as a business owner",
        ],
        "current_emotional_state": [
            "Frustrated negotiating the same conversations on every single deal",
        ],
        "pain_points_frustrations": [
            "Brand deal income is inconsistent and rate-negotiation heavy",
            "No system for teaching what they know beyond one-off DMs",
        ],
        "desires_aspirations": [
            "Consistent income not tied to negotiating every single brand deal",
            "A packaged way to teach what they know instead of one-off advice in DMs",
        ],
        "beliefs_assumptions": [
            "Believes more deals is the only way to grow income",
        ],
        "problem_language": [
            "'I keep negotiating the same conversation' / 'Deals are inconsistent'",
        ],
        "desire_language": [
            "'I want consistent income' / 'I want to teach what I know'",
        ],
        "objection_language": [
            "'I'm not a teacher, I just make content'",
        ],
        "challenge_specific_language": [
            "'Is this going to make me seem like a guru'",
        ],
        "current_actions": [
            "Filming and editing UGC content, DMing brands for deals",
        ],
        "decision_making_patterns": [
            "Convinced by other UGC creators monetizing expertise successfully",
        ],
        "learning_implementation": [
            "Wants a first offer live within days",
        ],
        "online_behavior": [
            "Posts UGC process content on TikTok and Instagram",
        ],
        "challenge_specific_objections": [
            "'This might compete with the deal income I already have'",
        ],
        "trigger_events": [
            "Just spent another negotiation cycle on a single deal",
        ],
        "urgency_drivers": [
            "Feels their skill has a ceiling tied to hours they can personally work",
        ],
        "registration_triggers": [
            "Seeing a peer successfully package expertise without seeming like a 'guru'",
        ],
        "coachability_assessment": [
            "7/10, open to structure around the business side specifically",
        ],
        "action_orientation_assessment": [
            "6/10, comfortable creating, hesitant on anything sales-feeling",
        ],
        "time_availability_assessment": [
            "20-35 hours/week split between deals and their own content",
        ],
        "learning_style": [
            "Visual, example-driven content over written frameworks",
        ],
        "commitment_level": [
            "Moderate, needs to see this doesn't compete with their existing deal income",
        ],
        "show_up_likelihood": [
            "High if the call feels like a peer conversation, not a sales call",
        ],
    },
    "youtube_automation": {
        "personal_demographics": [
            "Age range: 22-34, comfortable operating behind the scenes rather than on camera",
            "Location: Global, runs channels remotely with outsourced or solo production",
        ],
        "financial_profile": [
            "Ad revenue: Volatile, tied to views and RPM swings by niche and season",
            "Reinvestment: Spends on editors, scripts, or tools before the channel is fully proven",
        ],
        "where_they_work": [
            "Work environment: Solo operation or a small remote team of freelance editors",
            "Hours worked: 20-40 hours/week managing scripts, edits, and channel strategy",
        ],
        "media_consumption": [
            "Platforms: YouTube automation breakdown channels, Discord communities, X threads",
            "Trusted voices: Automators with visible, verifiable ad revenue and payout proof",
        ],
        "identity_self_perception": [
            "Sees themselves as a media operator/business builder, not a 'YouTuber'",
        ],
        "current_emotional_state": [
            "Anxious about income being entirely platform and algorithm dependent",
        ],
        "pain_points_frustrations": [
            "Income concentrated in ad revenue, which is volatile and platform-dependent",
            "Managing multiple channels alone with no delegation system",
        ],
        "desires_aspirations": [
            "An income stream beyond ad revenue that doesn't depend on the algorithm",
            "A delegation system so channels don't require their constant attention",
        ],
        "beliefs_assumptions": [
            "Believes more channels automatically means more stable income",
        ],
        "problem_language": [
            "'My revenue depends on RPM swings' / 'I can't manage this alone'",
        ],
        "desire_language": [
            "'I want income beyond ad revenue' / 'I want a delegation system'",
        ],
        "objection_language": [
            "'I don't have time to build a whole new offer'",
        ],
        "challenge_specific_language": [
            "'Is this going to distract from running my channels'",
        ],
        "current_actions": [
            "Managing scripts and edits across one or more channels",
        ],
        "decision_making_patterns": [
            "Convinced by automators with visible, verifiable ad revenue",
        ],
        "learning_implementation": [
            "Wants something layered on without disrupting current channels",
        ],
        "online_behavior": [
            "Active in automation Discords, follows revenue-proof creators",
        ],
        "challenge_specific_objections": [
            "'Teaching this might take away from the channels themselves'",
        ],
        "trigger_events": [
            "Just had a volatile ad revenue month with no clear cause",
        ],
        "urgency_drivers": [
            "Worried ad revenue alone isn't a durable business model",
        ],
        "registration_triggers": [
            "A clear, low-lift way to package their existing knowledge",
        ],
        "coachability_assessment": [
            "7/10, systems-minded and receptive to structure",
        ],
        "action_orientation_assessment": [
            "7/10, already builds repeatable production systems",
        ],
        "time_availability_assessment": [
            "20-40 hours/week, already stretched on production",
        ],
        "learning_style": [
            "Systemized checklists and SOPs over long-form theory",
        ],
        "commitment_level": [
            "Moderate, protective of time already committed to production",
        ],
        "show_up_likelihood": [
            "High if the call is scheduled around their production calendar",
        ],
    },
    "tiktok_shop": {
        "personal_demographics": [
            "Age range: 20-30, fast-moving, deeply embedded in TikTok's creator ecosystem",
            "Location: Global, concentrated wherever TikTok Shop is actively rolling out",
        ],
        "financial_profile": [
            "Shop revenue: Real and recent, but tied to a single platform's commission structure",
            "Reinvestment: Spends on product samples and content production to keep output high",
        ],
        "where_they_work": [
            "Work environment: Phone-first, content filmed anywhere, shop managed from an app",
            "Hours worked: 25-40 hours/week between filming, posting, and fulfillment coordination",
        ],
        "media_consumption": [
            "Platforms: TikTok itself, plus Discord and X communities tracking TikTok Shop trends",
            "Trusted voices: Other TikTok Shop sellers with recent, visible commission proof",
        ],
        "identity_self_perception": [
            "Sees themselves riding a real, current wave, aware it may not last forever",
        ],
        "current_emotional_state": [
            "Urgency, aware the opportunity window feels time-sensitive",
        ],
        "pain_points_frustrations": [
            "Revenue tied to a single platform's algorithm and commission structure",
            "No clear framework yet for teaching what's working, just 'watch what I do'",
        ],
        "desires_aspirations": [
            "Turn a hot moment into a lasting income stream, not just a spike",
            "A real, packaged playbook instead of ad-hoc advice to newer creators",
        ],
        "beliefs_assumptions": [
            "Believes the trend itself, not a system, is what's working",
        ],
        "problem_language": [
            "'This could disappear any time' / 'Everyone's copying the same tactics'",
        ],
        "desire_language": [
            "'I want this to last beyond the trend' / 'I want a real playbook'",
        ],
        "objection_language": [
            "'This trend might not last, why build a course around it now'",
        ],
        "challenge_specific_language": [
            "'Is this going to be outdated in a month'",
        ],
        "current_actions": [
            "Filming, posting, and fulfilling orders daily at high volume",
        ],
        "decision_making_patterns": [
            "Moves fast, decides on urgency and visible recent proof",
        ],
        "learning_implementation": [
            "Wants to launch a packaged offer within days",
        ],
        "online_behavior": [
            "Lives on TikTok, tracks trends in seller Discords",
        ],
        "challenge_specific_objections": [
            "'Packaging this takes time away from active selling'",
        ],
        "trigger_events": [
            "Noticed a flood of new sellers copying their exact tactics",
        ],
        "urgency_drivers": [
            "Fear the platform or trend shifts before they've built anything lasting",
        ],
        "registration_triggers": [
            "Seeing someone package this exact playbook before the window closes",
        ],
        "coachability_assessment": [
            "6/10, confident in their own method, open to packaging help",
        ],
        "action_orientation_assessment": [
            "8/10, moves fast, thrives on quick execution",
        ],
        "time_availability_assessment": [
            "25-40 hours/week, already high output",
        ],
        "learning_style": [
            "Fast, native-feeling video content over written guides",
        ],
        "commitment_level": [
            "High while the trend is hot, may fade if it cools",
        ],
        "show_up_likelihood": [
            "High if scheduled quickly, this audience moves fast",
        ],
    },
    "mmo_general": {
        "personal_demographics": [
            "Age range: 18-30, broad and platform-agnostic, exploring several income methods at once",
            "Location: Global, drawn to any content promising location-independent income",
        ],
        "financial_profile": [
            "Income from work: Entry-level job, gig work, or still studying, limited disposable income",
            "Spending history: May have already spent on a course or two chasing a different method",
        ],
        "where_they_work": [
            "Work environment: Whatever job or school schedule allows, exploring in spare hours",
            "Hours worked: Full-time job or school plus 10-15 hours/week exploring MMO content",
        ],
        "media_consumption": [
            "Platforms: YouTube 'make money online' compilations, TikTok side hustle content",
            "Trusted voices: Skeptical of most, drawn to whoever shows the most specific, credible proof",
        ],
        "identity_self_perception": [
            "Wants out of the 9-5 grind but hasn't found their specific path yet",
        ],
        "current_emotional_state": [
            "Fatigue and skepticism from years of overhyped 'guru' content",
        ],
        "pain_points_frustrations": [
            "Audience fatigue/skepticism toward anything that sounds like another guru pitch",
            "No single clear offer, content covers too many methods to build trust in one path",
        ],
        "desires_aspirations": [
            "One specific, credible path instead of a dozen half-explained options",
            "Proof the method actually works for someone starting from nothing",
        ],
        "beliefs_assumptions": [
            "Believes most 'make money online' offers are scams or already saturated",
        ],
        "problem_language": [
            "'Nothing I've tried actually works' / 'I don't know what to focus on'",
        ],
        "desire_language": [
            "'I want one clear path' / 'I want proof this works for a beginner'",
        ],
        "objection_language": [
            "'How is this different from every other course promising this'",
        ],
        "challenge_specific_language": [
            "'Is this just another overhyped opportunity'",
        ],
        "current_actions": [
            "Watching broad 'ways to make money online' content, researching options",
        ],
        "decision_making_patterns": [
            "Prone to research paralysis across too many options",
        ],
        "learning_implementation": [
            "Needs a quick early win to stay engaged past week one",
        ],
        "online_behavior": [
            "Consumes MMO compilation videos and side hustle TikTok content",
        ],
        "challenge_specific_objections": [
            "'I've already spent money on a course that didn't work'",
        ],
        "trigger_events": [
            "Another paycheck that didn't stretch far enough",
        ],
        "urgency_drivers": [
            "Watching peers find something that works while they're still searching",
        ],
        "registration_triggers": [
            "Someone with zero prior experience getting a specific, real result",
        ],
        "coachability_assessment": [
            "5/10, skeptical by default, needs early proof to buy in",
        ],
        "action_orientation_assessment": [
            "5/10, prone to research paralysis across too many options",
        ],
        "time_availability_assessment": [
            "10-15 hours/week squeezed around a job or school",
        ],
        "learning_style": [
            "Simple, beginner-paced, step-by-step over advanced strategy",
        ],
        "commitment_level": [
            "Low to moderate until the first real result lands",
        ],
        "show_up_likelihood": [
            "Moderate, most likely group to no-show without a reminder",
        ],
    },
}

DEFAULT_ICP_RESEARCH = {
    "personal_demographics": [
        "Age range: 22-32, active across YouTube, Instagram, and TikTok",
        "Location: Global, drawn to flexible, location-independent income",
    ],
    "financial_profile": [
        "Income: Inconsistent month to month, still finding a repeatable model",
    ],
    "where_they_work": [
        "Work environment: Remote, self-directed, laptop or phone based",
        "Hours worked: 20-40 hours/week around other commitments",
    ],
    "media_consumption": [
        "Platforms: YouTube, Instagram, TikTok, wherever their niche's audience lives",
        "Trusted voices: Practitioners with visible, specific proof over polished marketers",
    ],
    "identity_self_perception": [
        "Sees themselves as building something real, still proving it to themselves",
    ],
    "current_emotional_state": [
        "Frustrated at inconsistency despite real effort",
    ],
    "pain_points_frustrations": [
        "Inconsistent revenue despite consistent content output",
        "No clear funnel turning audience attention into paying clients/students",
    ],
    "desires_aspirations": [
        "A repeatable system instead of inconsistent, one-off results",
    ],
    "beliefs_assumptions": [
        "Believes more effort alone will fix an inconsistent result",
    ],
    "problem_language": [
        "'Nothing feels consistent yet' / 'I don't have a clear system'",
    ],
    "desire_language": [
        "'I want a repeatable system' / 'I want this to be a stable income'",
    ],
    "objection_language": [
        "'I've been burned by a past offer that overpromised'",
    ],
    "challenge_specific_language": [
        "'Is this going to be another generic course'",
    ],
    "current_actions": [
        "Posting content, testing different approaches without a clear system",
    ],
    "decision_making_patterns": [
        "Convinced by someone similar getting a specific, credible result",
    ],
    "learning_implementation": [
        "Implements quickly once they trust the process",
    ],
    "online_behavior": [
        "Active on YouTube, Instagram, and TikTok in their niche",
    ],
    "challenge_specific_objections": [
        "'What if this doesn't work for my specific situation'",
    ],
    "trigger_events": [
        "Another period of inconsistent results with no clear reason why",
    ],
    "urgency_drivers": [
        "Feeling behind others who've already found a repeatable system",
    ],
    "registration_triggers": [
        "Seeing someone similar get a specific, credible result",
    ],
    "coachability_assessment": [
        "6/10, open to structure if it's concrete and specific",
    ],
    "action_orientation_assessment": [
        "6/10, will act once they trust the process",
    ],
    "time_availability_assessment": [
        "20-40 hours/week, fit around other commitments",
    ],
    "learning_style": [
        "Short, practical content over long theory",
    ],
    "commitment_level": [
        "Moderate, needs an early win to stay engaged",
    ],
    "show_up_likelihood": [
        "Moderate to high if the call feels specific to them",
    ],
}


def get_icp_research(niche):
    return ICP_RESEARCH.get(niche, DEFAULT_ICP_RESEARCH)

DEFAULT_ICP_CONTENT = {
    "who": "A results-driven audience actively looking for a clear path to their next income level.",
    "pain_points": [
        "Inconsistent revenue despite consistent content output",
        "No clear funnel turning audience attention into paying clients/students",
        "Uncertainty about what to sell next or how to price it",
    ],
    "stuck_point": "The audience and credibility exist, the offer connecting them to revenue doesn't yet.",
    "awareness_level": "problem_aware",
    "headline_earning": "$10K A Month",
    "headline_mechanism": "Online",
    "process_action": "Build Your First Income Stream Online",
}


def get_icp_content(niche):
    return NICHE_ICP_CONTENT.get(niche, DEFAULT_ICP_CONTENT)
