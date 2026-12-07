# 07 - Search in the AI era: SEO + GEO + AEO

## Definitions (use consistently in deliverables)
- **SEO** - ranking in classic search results (Google, Bing).
- **AEO (answer engine optimization)** - being the answer/recommendation in AI assistants and answer surfaces (ChatGPT, Perplexity, Gemini, Claude, Copilot, Google AI Overviews / AI Mode).
- **GEO (generative engine optimization)** - academic/industry term for optimizing content visibility inside generative engine responses; in practice used interchangeably with AEO. Origin: Aggarwal et al., "GEO: Generative Engine Optimization", KDD 2024 (https://arxiv.org/abs/2311.09735) - reports that GEO methods can boost visibility by up to 40% in generative engine responses, with effects varying by domain.

## Why it matters (sourced facts only)
- Ahrefs analysed 300,000 keywords and found the presence of an AI Overview correlated with a 34.5% lower average CTR for the top-ranking page vs similar informational keywords without one (https://ahrefs.com/blog/ai-overviews-reduce-clicks/). Implication: rankings alone under-measure visibility; track AI citations and conversions, not just clicks.
- Google's guidance for AI features in Search (AI Overviews, AI Mode): foundational SEO best practices still apply, and to be eligible a page must be indexed and eligible to be shown in Google Search with a snippet (https://developers.google.com/search/docs/appearance/ai-features). Helpful, people-first content guidance: https://developers.google.com/search/docs/fundamentals/creating-helpful-content
- Ethan Smith (Graphite) on Lenny's Podcast says ChatGPT traffic converted about 6x better than Google search in his observations, and that early-stage companies can appear in AI answers far faster than they can rank in classic SEO (https://www.lennysnewsletter.com/p/the-ultimate-guide-to-aeo-ethan-smith). Treat as practitioner observation, not a universal benchmark.

## AEO/GEO playbook (adapted from Ethan Smith's 7-step approach + Sygnific SEO practice)
1. **Build the question set.** Turn money keywords, competitor-brand terms, competitors' paid keywords, "best X for Y", "X vs Y", "X alternative", "is X safe/legit", pricing and local questions into 20-50 natural-language prompts. Include the client's language (e.g., Serbian queries) and English if the market is international.
2. **Baseline visibility.** Run the prompts across assistants (fresh sessions, logged out where possible, note location/language). Record: mentioned (Y/N), position, sentiment/accuracy, competitors mentioned, cited URLs. Repeat monthly (answers vary run to run - use several runs per prompt and report share of voice, not a single screenshot).
3. **Map citation sources.** Which domains get cited: listicles/"best of" articles, review sites (G2, Capterra, Trustpilot, Google reviews), Reddit/Quora threads, YouTube, Wikipedia/Wikidata, directories, news. These are the off-site targets.
4. **On-site: answer-first pages.**
   - One page per core question/use case/comparison (e.g., "[Brand] vs [Competitor]", "Best [category] for [audience]", "Is [competitor] safe for [use]?") with a direct answer in the first paragraph, then specifics, tables, FAQs.
   - Help center / docs / FAQ pages cover the long tail of follow-up questions - often the highest-ROI AEO asset.
   - Original data, clear facts (pricing, specs, locations, hours), author expertise, dates updated.
   - Structured data where relevant (Organization, Product/SoftwareApplication, FAQ only where it reflects visible content, LocalBusiness/MedicalClinic - https://schema.org/MedicalClinic, Product + Offer for shops).
   - Crawlability: server-rendered key content, fast pages, robots.txt does not block AI crawlers the client wants (decide consciously: OAI-SearchBot/ChatGPT-User, PerplexityBot, Google-Extended, ClaudeBot, etc.), XML sitemap, optional llms.txt (https://llmstxt.org/) as a low-cost experiment (adoption by AI engines is not guaranteed).
5. **Off-site: earn citations.**
   - Get included in the listicles/comparisons already cited (outreach, affiliate/partner relationships, providing accurate data to authors).
   - Reddit/community participation from real people with disclosure; no spam.
   - YouTube explainers/demos (videos are frequently cited).
   - Reviews on the platforms the assistants cite; Google Business Profile for local.
   - PR/data studies that create citable facts.
6. **Consistency of entity facts.** Same name, category sentence, founders, pricing, locations across site, LinkedIn, Crunchbase, directories, Wikipedia/Wikidata (if notable), app stores.
7. **Experiment and measure.** Change a set of pages/prompts, keep a control set, compare share of voice and AI referral traffic after 4-8 weeks.

## Measurement
- **Share of AI voice** = % of prompt runs where the brand is mentioned (and % where it is the top recommendation), per assistant, per topic cluster.
- **AI referral traffic** in GA4: sessions from chatgpt.com, perplexity.ai, gemini.google.com, copilot.microsoft.com, claude.ai etc. (custom channel group "AI assistants").
- **Conversions from AI referrals** and branded search growth (people often see the brand in AI, then search it).
- Classic SEO: non-branded clicks/impressions (GSC), rankings for money terms, referring domains.
- Self-reported attribution: add "ChatGPT/AI assistant" to "How did you hear about us?" forms.

## Archetype specifics
- **SaaS/AI**: comparison & alternative pages, integration pages, docs, "is X safe" content, GitHub/README, developer communities, listicle inclusion.
- **E-commerce**: category pages with buying guides, product structured data and complete feeds (Google Merchant Center), reviews, size/fit/materials facts, FAQ; marketplace presence.
- **Clinics/local**: Google Business Profile completeness (categories, services, photos, Q&A, posts; guidelines https://support.google.com/business/answer/3038177), reviews velocity and replies, service pages per treatment with price ranges and doctor credentials, local citations/directories, "best [service] in [city]" prompt tracking in Serbian.

## What NOT to do
- Mass AI-generated pages with no original value (Ethan Smith reports AI-generated content does not work well; Google's helpful-content guidance).
- Fake reviews, astroturfed Reddit posts, hidden text for LLMs, misleading comparison claims.
