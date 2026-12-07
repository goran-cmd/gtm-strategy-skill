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

## Competitor research discipline (adapted from marketingskills `competitors`, PMM-Skills `competitor-profiling`, LMTY `competitive-*`)
- **Evidence discipline**: nothing about a competitor from memory. Each price, plan, feature, date or claim comes from a page/tool read in this run, with URL and date. Unknown = "not found".
- **Honesty builds trust**: comparison content must be fair; acknowledge where competitors win. It is also what AI assistants cite.
- **Classify every capability/claim** as: *table stakes* (everyone has it), *parity*, *differentiated* (and provable), *behind*, or *ambiguous*. Only differentiated + provable items go into positioning.
- **Competitor data file**: one structured source of truth (`evidence/competitors.md` or CSV) feeding all comparison pages, battlecards and pricing tables, so updates happen once.
- **Customer-voice mining**: for each alternative, extract top themes from reviews/Reddit ranked by frequency x intensity, with verbatim quotes; separate complaints about the *category* from complaints about *one vendor*.
- **Independent/third-party scorecards and listicles**: record whether the client appears; these shape AI answers (see `07`).
- **Win/loss and objection log** (when client has deals/leads): why they chose us, someone else, or nobody; top objections with exact words.

## Market-quality gate and sizing
Run the problem size x frequency gate and at least two sizing methods (`13-sizing-and-budget.md`) before committing to a beachhead.

## Baseline scorecard
In Audit mode or when the client already has a GTM, score the 12 dimensions in `14-gtm-health-scorecard.md` as the Phase 2 baseline.
