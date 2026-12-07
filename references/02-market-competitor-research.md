# 02 - Market & competitor research

## Principles
- Research to make decisions, not to fill slides. Each finding should change a choice (who, what, how, where, how much).
- Always record **source URL + date**. Tool numbers are **estimates** - say so.
- Map **true alternatives** (April Dunford): what would customers do if the client did not exist? Direct competitors, adjacent tools, generic tools (e.g., ChatGPT), agencies/freelancers, spreadsheets/DIY, doing nothing.

## Research checklist
1. **Category & demand**
   - Keyword demand for category, problem, use-case, "best X", "X vs Y", "X alternative", "is X safe/legit", price terms, local terms ("[service] Beograd"). Use Ahrefs Keywords Explorer / DataForSEO / Google Keyword Planner. Note country (RS, US, DE...).
   - Trend direction (Google Trends, Ahrefs volume history).
   - Community demand: Reddit threads, Facebook groups, forums, YouTube comments.
2. **Competitors** (5-10, fill `templates/competitor-matrix.md`)
   - Positioning in their own words (homepage H1/H2, meta title)
   - Target customer and use cases claimed
   - Pricing and packaging (screenshot/URL + date)
   - Proof: logos, reviews, ratings, case studies, certifications, audits
   - Channels: organic traffic estimate & top pages, paid keywords, social presence, communities, partnerships, marketplaces, PR
   - Weaknesses: 1-3 star reviews, Reddit complaints, missing features
3. **AI-answer landscape (GEO/AEO)**
   - Run 10-30 buying questions across ChatGPT, Perplexity, Gemini, Google AI Overviews/AI Mode, Claude, Copilot. Record: mentioned brands, order, sentiment, cited URLs.
   - List the third-party pages that get cited (listicles, comparison sites, Reddit threads, YouTube, review platforms). These are the PR/outreach targets.
4. **Customer voice**: mine reviews of client + competitors for jobs, pains, words used, objections. Group into themes.
5. **Macro/trends**: regulation, platform shifts (e.g., AI search reducing clicks), technology trends that make the client's approach timely (Dunford's "relevant trend").

## Useful tool queries (when connectors exist)
- Ahrefs: `site-explorer-metrics` (mode=subdomains), `site-explorer-domain-rating`, `site-explorer-top-pages`, `site-explorer-organic-keywords`, `site-explorer-paid-pages`, `site-explorer-organic-competitors`, `keywords-explorer-overview` / `matching-terms`. Ahrefs returns CPC in **cents**.
- DataForSEO: SERP API (who ranks, SERP features incl. AI Overview), keyword data, Labs competitors, backlinks, and LLM-mention endpoints if available.
- GA4 / Search Console: real baselines; branded vs non-branded split.

## Market sizing (only as much as needed)
Bottom-up: number of reachable target accounts/customers x realistic adoption x price = serviceable obtainable market for the next 12-24 months. Show assumptions. Avoid top-down TAM numbers from press releases unless sourced and relevant.

## Output: insights list
Write 3-5 insights in the format: **Observation (evidence) -> Implication -> Recommended action**.
Example: "Competitor X ranks for 'best private AI' listicles and is cited by Perplexity; client is absent from all 15 tested prompts (prompt panel, 2026-12-07) -> AI assistants won't recommend the client -> prioritize listicle inclusion + comparison pages in month 1."
