# 07 - Search in the AI era: SEO + GEO + AEO

## Definitions (use consistently in deliverables)
- **SEO** - ranking in classic search results (Google, Bing).
- **AEO (answer engine optimization)** - being the answer/recommendation in AI assistants and answer surfaces (ChatGPT, Perplexity, Gemini, Claude, Copilot, Google AI Overviews / AI Mode).
- **GEO (generative engine optimization)** - academic/industry term for optimizing content visibility inside generative engine responses; in practice used interchangeably with AEO. Origin: Aggarwal et al., "GEO: Generative Engine Optimization", KDD 2024 (https://arxiv.org/abs/2311.09735) - reports that GEO methods can boost visibility by up to 40% in generative engine responses, with effects varying by domain. Google's own guide says that for Google Search, this work is still SEO (https://developers.google.com/search/docs/fundamentals/ai-optimization-guide, updated 2026-12-02). Keep the AEO/GEO labels for ChatGPT, Perplexity, Claude and the Gemini app, where Google's guide does not apply.

## Why it matters (sourced facts only)
- Ahrefs analysed 300,000 keywords and found the presence of an AI Overview correlated with a 34.5% lower average CTR for the top-ranking page vs similar informational keywords without one (https://ahrefs.com/blog/ai-overviews-reduce-clicks/). Implication: rankings alone under-measure visibility; track AI citations and conversions, not just clicks.
- Google's guidance for AI features in Search (AI Overviews, AI Mode): foundational SEO best practices still apply, and to be eligible a page must be indexed and eligible to be shown in Google Search with a snippet (https://developers.google.com/search/docs/appearance/ai-features). Helpful, people-first content guidance: https://developers.google.com/search/docs/fundamentals/creating-helpful-content
- Ethan Smith (Graphite) on Lenny's Podcast says ChatGPT traffic converted about 6x better than Google search in his observations, and that early-stage companies can appear in AI answers far faster than they can rank in classic SEO (https://www.lennysnewsletter.com/p/the-ultimate-guide-to-aeo-ethan-smith). Treat as practitioner observation, not a universal benchmark.

## AEO/GEO playbook (adapted from Ethan Smith's 7-step approach + Sygnific SEO practice)
1. **Build the question set.** Turn money keywords, competitor-brand terms, competitors' paid keywords, "best X for Y", "X vs Y", "X alternative", "is X safe/legit", pricing and local questions into 20-50 natural-language prompts. Include the client's language (e.g., Serbian queries) and English if the market is international.
2. **Baseline visibility.** Run the prompts across assistants (fresh sessions, logged out where possible, note location/language). Record cited, mentioned and recommended separately, plus sentiment, competitors named and cited URLs. Keep the prompt list stable and repeat monthly (answers vary run to run; use several runs per prompt, with the sample size, never one screenshot).
3. **Map citation sources.** Which domains get cited: listicles/"best of" articles, review sites (G2, Capterra, Trustpilot, Google reviews), Reddit/Quora threads, YouTube, Wikipedia/Wikidata, directories, news. These are the off-site targets.
4. **On-site: answer-first pages.**
   - One strong page per real use case or fair comparison (for example "[Brand] vs [Competitor]", "Is [competitor] safe for [use]?") with a direct answer in the first paragraph, then specifics, tables and FAQs. A self-ranked "best [category]" page is not the default; see query fan-out below.
   - Help center / docs / FAQ pages cover the long tail of follow-up questions - often the highest-ROI AEO asset.
   - Original data, clear facts (pricing, specs, locations, hours), author expertise. Change a visible date only after a substantive edit.
   - Structured data where relevant (Organization, Product/SoftwareApplication, FAQ only where it reflects visible content, LocalBusiness/MedicalClinic - https://schema.org/MedicalClinic, Product + Offer for shops).
   - Crawlability: server-rendered key content, fast pages, XML sitemap. Decide crawler access **by purpose**, not with one "AI bots" switch: search discovery (`Googlebot`, `Bingbot`, `OAI-SearchBot`, `PerplexityBot`, `Claude-SearchBot`), user-triggered fetch (`ChatGPT-User`, `Claude-User`, `Perplexity-User`), and training or grounding controls (`GPTBot`, `ClaudeBot`, `Google-Extended`, `CCBot`). Confirm current names in each vendor's crawler docs before writing robots.txt. Google's Search generative AI inclusion is a Search Console setting, separate from `Google-Extended` (https://support.google.com/webmasters/answer/16908024?hl=en).
   - llms.txt (https://llmstxt.org/) is optional for other systems. Google Search ignores it: it neither helps nor hurts rankings or AI Overviews (Google's guide, 2026-12-02). A missing file is not a Google defect. Do not add special markup, chunked pages, or a markdown pricing file in order to "rank in Google AI."
5. **Off-site: earn citations.**
   - Get included in the listicles/comparisons already cited (outreach, affiliate/partner relationships, providing accurate data to authors).
   - Reddit/community participation from real people with disclosure; no spam.
   - YouTube explainers/demos (videos are frequently cited).
   - Reviews on the platforms the assistants cite; Google Business Profile for local.
   - PR/data studies that create citable facts.
6. **Consistency of entity facts.** Same name, category sentence, founders, pricing, locations across site, LinkedIn, Crunchbase, directories, Wikipedia/Wikidata (if notable), app stores.
7. **Experiment and measure.** Change a set of pages/prompts, keep a control set, compare share of voice and AI referral traffic after 4-8 weeks.

## Measurement
- **Share of AI voice**, from the stable prompt panel: % of runs cited, % mentioned, % recommended, per assistant, per topic cluster, with the sample size ("recommended on 3 of 5 runs"). One screenshot is an anecdote.
- **Google Search Console**, when the client has access. The Generative AI performance report (https://support.google.com/webmasters/answer/16984139?hl=en; announced 2026-12-01, https://developers.google.com/search/blog/2026/12/search-generative-ai-insights) shows clicks, impressions and average CTR for AI Overviews and AI Mode combined, plus a separate Discover report. Insights adds query groups and impression share as a five-band range (0–20% through 80–100%) for groups with enough impressions; the card is rolling out and is not on every property yet. The report excludes the Gemini app and Search Labs. Platform properties (YouTube, Instagram, TikTok, X) can be verified and, where Search Console has grouped them, read inside a property group.
- **How to read it.** Kevin Indig's 9-site read (software, finance, consumer; https://www.growth-memo.com/p/everything-we-ever-wanted-to-know, 2026-12-07) reports that the main Web performance report has included these AI clicks since 18 May 2026, so he uses AI clicks / Web clicks as a share at site-total level, and that subtracting AI from Web on country- or device-split rows produces impossible negative counts on most of those rows. Confirm both points on the client's property before combining the reports. His click-share and CTR deltas stay in that piece; they are not a client target. Pages appear and disappear week to week, so compare periods and do not forecast from one spike. Say whether the goal is impressions (being in the conversation: https://developers.google.com/search/blog/2026/12/the-ai-search-conversation) or clicks.
- **Before a content program**, check Settings → Search generative AI. Excluding the property removes its links from AI Overviews, AI Mode and generative AI in Discover, and stops that content grounding those answers. The rest of Search ranking is unaffected. Record the current setting and the baseline before anyone changes it. For EEA users, Google also documents aggregator and supplier units inside those AI features (https://developers.google.com/search/docs/appearance/aggregator-feature, https://developers.google.com/search/docs/appearance/supplier-feature); eligibility still requires inclusion in Search generative AI features. There is no separate EEA opt-out.
- **GA4.** If Search Console is linked, the Generative AI report (https://support.google.com/analytics/answer/19061024?hl=en) repeats those Google clicks, impressions and CTR from 18 May 2026, and it does not combine them with sessions or key events. Do not force the two systems to match. Sessions from chatgpt.com, perplexity.ai, claude.ai, copilot.microsoft.com and gemini.google.com are a different channel group.
- **Branded search** and a required "how did you hear about us?" (with an AI option and a free-text "what did you ask?"). Many people see the brand in an answer and then search it.
- Classic SEO: non-branded clicks and impressions, rankings for money terms, referring domains.
- Classify the domains an assistant cites (owned, competitor, editorial, community, review/directory) per assistant. That mix decides whether the next action is an on-site page or off-site proof.

## Archetype specifics
- **SaaS/AI**: comparison & alternative pages, integration pages, docs, "is X safe" content, GitHub/README, developer communities, listicle inclusion.
- **E-commerce**: category pages with buying guides, product structured data and complete feeds (Google Merchant Center), reviews, size/fit/materials facts, FAQ; marketplace presence.
- **Clinics/local**: Google Business Profile completeness (categories, services, photos, Q&A, posts; guidelines https://support.google.com/business/answer/3038177), reviews velocity and replies, service pages per treatment with price ranges and doctor credentials, local citations/directories, "best [service] in [city]" prompt tracking in Serbian.

## What NOT to do
- Mass AI-generated pages, or a URL per query variant, with no original value (Google's scaled content abuse policy; helpful-content guidance). Google's guide asks for non-commodity pages: a first-hand point of view, accurate dated facts, structure a person can follow. A generic "7 tips" article is the pattern to avoid.
- Cosmetic freshness: changing "last updated" or `dateModified` without a substantive edit.
- Chunking pages "for AI", rewriting in a special AI style, or chasing inauthentic mentions. Google says none of these are how its generative AI features work.
- Treating schema or llms.txt as a requirement for Google's AI features. Schema still matters for rich results. llms.txt is only for systems that actually read it.
- Fake reviews, astroturfed Reddit posts, hidden text for LLMs, misleading comparison claims.
- Pasting a vendor or a 9-site study's percentages into the client's target.

## Query fan-out (plan topics, not single keywords)
Google's generative AI features issue concurrent related queries to build an answer (query fan-out; https://developers.google.com/search/docs/fundamentals/ai-optimization-guide). Other assistants behave similarly. For each core question, list 5-10 sub-questions (definition, alternatives, price, safety, how-to, local variants, objections) and cover them as sections on a few strong pages. Publishing a new URL for every wording variant, in order to match fan-out queries, is the pattern Google calls out as scaled content abuse. When an assistant shows the searches it ran, log those queries onto the stable prompt list.

Keep the prompt list stable month to month (same intents, same assistants, several runs each). Record four outcomes separately, adapted from the visibility ladder in coreyhaines31/marketingskills `ai-seo` (MIT): **retrieved** (used, often invisible without logs), **cited** (a link to the client is a source), **mentioned** (the brand is named), **recommended** (it is on the shortlist a buyer would act on) or **recommended against**. A citation means the page was useful to consult. A recommendation mostly reflects what the rest of the web says (reviews, communities, press, video). For a brand that is not yet the consensus pick, a self-ranked "best X" page can hand competitors' names to the model. Prefer a fair comparison: the alternative's real strength, then the specific job where the client is the better fit. An assistant's answer is evidence of visibility, not a fact about the product. If it states a wrong price or limit, fix the canonical page and the third parties repeating the error.

## Deterministic check + judgment (two halves)
1. **Deterministic**: run `python3 scripts/ai_readiness_check.py <url> --pages 5 --json gtm/<client>/evidence/readiness.json`. It reports robots.txt rules per AI/search crawler, sitemap, llms.txt, title/meta/canonical/lang/h1/JSON-LD per page, and a server-rendered signal. It reports facts only; it does not score content. Treat flags as "to review", not automatically as defects (e.g., a missing canonical or JSON-LD is only a problem if it matters for the page type; some bots may be blocked intentionally).
2. **Judgment** - read 3-5 key pages as if you were an AI assistant looking for something to cite. Write the rationale first, then score 0-5:
   - **Answer readiness**: is the direct answer in the first paragraph, and is it non-commodity (a fact or experience only this client can claim)? (0 = promotional or generic tips, 5 = definition-first, with specifics)
   - **Quotability**: can a short self-contained passage be lifted as-is? (roughly 40-60 words is a common rule of thumb, not a verified threshold) tables, lists, answer blocks
   - **Evidence density**: named sources, dated facts, numbers, original data vs adjectives
   - **Entity clarity**: who/what/where is stated consistently (brand, category sentence, location, authors, credentials)
   - **Depth & coverage**: sub-questions covered (fan-out), comparison and objection content
   - **Freshness & trust**: substantive updates (the date matches a real edit), authorship, reviews/third-party proof
   Do not quote vendor "X times more citations" statistics unless you have the primary study; if you cite one, give the source and year.

## Local / clinic audit dimensions (adapted from claude-seo `seo-local`; no weights copied)
Google Business Profile completeness (categories, services, hours, photos, Q&A, posts) - reviews (count, rating, velocity, owner replies) - local on-page (service x city pages, doctors/credentials, prices) - NAP consistency and citations - local schema (LocalBusiness/MedicalClinic) - local links and mentions. Add AI-answer check: "best [service] in [city]" prompts in Serbian and English.

## E-commerce audit dimensions
Feed quality (titles, GTIN/brand, availability, price accuracy, Merchant Center diagnostics) - category pages with buying guides - Product/Offer/Review schema - faceted-navigation indexation control - page speed/mobile - comparison and "best X for Y" content - reviews - marketplace presence - AI-answer check for product-category prompts.

## Guard against false fixes
Before recommending a fix, confirm the problem exists in the data (live HTML, GSC, crawl). Recommendations that "fix" something already fine are the most common failure of automated SEO skills (aleclindz/seo-skill-bench measures this as "trap avoidance").
