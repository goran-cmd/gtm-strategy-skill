# Wisp (usewisp.io) - Go-to-Market Strategy (worked example)

> **How this example was produced:** by following `SKILL.md` phases 1-8 using desk research only (no client interview yet), on 2026-12-07, then sanity-checked against skill v1.2 on 2026-12-14. Delivered in **English** because Wisp sells globally in English (site also has a German landing page); for a Serbian-language deliverable, translate per the language rule. Everything not sourced is labelled **Hypothesis**. Ahrefs figures are **estimates** pulled 2026-12-07 (US database unless noted; CPC converted from cents to USD).

**Prepared by:** Sygnific | **Date:** 2026-12-14 | **Version:** 1.2 (desk-research draft; v1.1 body, v1.2 check) | **Mode:** Full engagement, pre-interview

> **v1.2 sanity check (2026-12-14), desk research only.** The v1.1 beachhead (technical operators, confidential-work use case) and hybrid motion (PLG Desktop, sales-assisted Teams, sales/developer-led Embed) still hold. New checks, applied to the live site: (1) **Who sees it / who chooses.** Desktop: the user sees and chooses; "verifiably private agent" is still an unfamiliar category for many buyers, and "AI notetaker" / "AI chat" are commodity frames the canvas already refuses. Teams: someone else chooses (security/IT; the booking page says bring your security lead). Embed: inside another product — title and H1 on this date are "Private AI expert inside your product", so the host can swap the SDK unless the host's buyer or the host's end users ask for Wisp. Full canvases for Teams and Embed still wait on interviews. (2) **Creators.** A paid creator roster fails the fit test for the lawyer beachhead (real client work cannot be shown). YouTube stays a founder demo on synthetic files, inside the existing inner-ring content test, not a new primary channel. (3) **Search measurement.** No Search Console access, so generative-AI clicks stay a Gap. `scripts/ai_readiness_check.py https://usewisp.io --pages 4` on 2026-12-14 matched 2026-12-07: robots allow all listed crawlers except `/keystatic` and `/api/`; sitemap has 22 URLs with `lastmod`; no llms.txt (not a Google defect); the four pages are server-rendered with one H1 and a meta description; no JSON-LD; homepage has no canonical. Homepage title tag is "Wisp — AI that keeps your secrets" while the H1 remains "AI for things you can't afford to leak" — pick one canonical line before the next PR pass. (4) **No call recordings** were available to mine.

> **What changed vs v1.0 of this example (dry-run of skill v1.1):** (1) the new mandatory *product-line inventory* step found that v1.0 had missed two of Wisp's three commercial lines - **Wisp for Teams** (sales-led, `/booking`) and **Wisp Embed** (SDK for platforms, `/embed`, docs, AGPL-3.0 repo) - and had wrongly stated there was "no team plan" and "no sales motion"; the motion is now **hybrid**. (2) New *Inputs and assumptions* table and Sourced/Assumed/Gap labels. (3) New market-quality gate and search-led sizing, which shows category search alone cannot carry a $20-50/month product in 90 days. (4) New deterministic readiness check (`scripts/ai_readiness_check.py`) results. (5) Positioning stress-test and trade-offs. (6) 12-dimension health scorecard.

## 0. Inputs and assumptions
| Item | What was used, missing or assumed | Label |
|---|---|---|
| usewisp.io, /private-ai, /transcripts, /runtime, /booking, /embed, docs.usewisp.io, docs.embed.usewisp.io (2026-12-07) | Used: product lines, claims, pricing, FAQ | Sourced |
| Ahrefs (US DB, 2026-12-07) | Used: keyword volumes/KD/CPC, traffic estimates | Sourced (estimates), Medium |
| scripts/ai_readiness_check.py run 2026-12-07 and re-run 2026-12-14 | Used: crawler rules, sitemap, schema, canonical facts. Same flags both days | Sourced, High |
| Search Console Generative AI report | Not available in this desk run | Gap |
| LinkedIn company/CEO posts | Used: team size, launch dates | Sourced, Medium |
| Wisp user counts, conversion, retention, CAC, revenue | Missing. All funnel rates in sizing are placeholders | Gap |
| Activation event definition | Missing. "First verified chat on a file" is proposed | Assumed |
| Which product line currently earns revenue | Missing | Gap |
| Competitor prices (Maple, Confer) | Taken from a competitor-authored page, not vendor pages | Sourced, Low |

---

## 1. Executive summary

- **What Wisp is:** a desktop app and runtime for a *verifiably private* AI agent. The agent, chats, files, memory and connector tokens stay encrypted on the user's machine; prompts go to open-weight models (Kimi, GLM, DeepSeek, Qwen) running inside Intel TDX trusted execution environments (via Phala, Tinfoil as fallback), and the app checks a cryptographic attestation before sending anything. It also includes a private on-device meeting notetaker, skills, connectors, a CLI/runtime (`wisp serve`, schedules, Telegram/Slack) and a Hermes Agent integration. Sources: https://usewisp.io/, https://docs.usewisp.io/how-it-works/tee, https://usewisp.io/runtime, https://usewisp.io/transcripts
- **Goal (proposed, to confirm):** reach a repeatable acquisition engine for self-serve paid users within 90 days; establish baselines in the first 30 days and set numeric targets from them.
- **Beachhead (Hypothesis):** *privacy-conscious technical operators* - startup founders/executives and engineers (crypto/web3 and security-minded tech first) who already use AI agents daily and handle confidential data (code, cap tables, board calls, client contracts).
- **Positioning line:** *Wisp is the private AI agent for confidential work: it works on your files, calls and accounts like ChatGPT or Claude - but nobody, not even Wisp, can read, store or train on your data, and you can verify it.*
- **Motion: hybrid, by product line.** Wisp Desktop = product-led (Free/Starter/Professional/Max). Wisp for Teams = sales-assisted (demo-led: "bring your security lead"), fed by product-qualified leads from Desktop. Wisp Embed = sales-led/developer-led for platforms (fintech, HR/payroll, health, legal, tax). Rejected: pure PLG for all three (Teams and Embed need security review and a scoped integration) and pure sales-led (Desktop ACV of $20-200/month cannot fund it).
- **Priority channels (Bullseye top 3):** (1) SEO + AEO (comparison/alternative/"is X safe" pages, listicle and scorecard inclusion), (2) agent ecosystems & developer communities (Hermes/OpenClaw users, MCP, GitHub, Reddit, Hacker News), (3) founder-led content + "verifiable privacy" PR (proof assets: open-sourced builds, third-party audit, leak tracker).
- **Pricing:** keep Free / $20 / $50 / $200 + prepaid credits; make allowances concrete, add a dedicated pricing page and annual billing for Desktop; publish a clear Teams pricing/pilot path (today it is demo-only); test per-seat pooled-credit pricing.
- **Biggest gaps found:** near-zero organic search footprint (Ahrefs: DR 14, ~39 est. organic visits/month, 1 ranking keyword) while the category has low-difficulty demand; Wisp is **absent** from the third-party "best private AI" comparisons that shape AI answers; proof claims are slightly ahead of public evidence (FAQ says binaries are open-source; docs say "we'll open-source it soon").
- **Open decision (Gap):** which of the three lines is the revenue priority for the next 90 days. This plan treats Desktop as the volume/learning engine and Teams as the monetisation path, and runs Embed as a separate founder-led track so it does not dilute the Desktop message.
- **Decisions needed from Wisp:** confirm beachhead; commit to open-sourcing/attestation transparency timeline; approve comparison-page program; decide paid-search policy (competitor-brand bidding).

---

## 2. Situation & market insights

### 2.0 Product-line inventory (Sourced, 2026-12-07)
| Line | Audience | Motion | Price signal | URL |
|---|---|---|---|---|
| Wisp Desktop (Mac, Windows, Linux; mobile mentioned on /booking) | Individuals and professionals with confidential work | Self-serve PLG | Free / $20 / $50 / $200 per month + credits | https://usewisp.io/ |
| Private notetaker (feature + landing page, main paid-search page) | Founders, execs, legal, HR, research | Self-serve | Part of Desktop plans | https://usewisp.io/transcripts |
| Wisp Runtime (CLI, `wisp serve`, schedules, Telegram/Slack) | Developers, agent builders | Self-serve, credits-only billing | Prepaid credits, per-token prices | https://usewisp.io/runtime |
| Wisp for Hermes (plugin) | Hermes Agent users | Developer / ecosystem | Uses Wisp balance | https://github.com/ConfidentialCrabComputing/wisp-hermes-plugin |
| **Wisp for Teams** | Companies whose security/IT/legal must approve AI ("bring your security lead") | **Sales-assisted: Book a demo, pilot plan for one team** | Not public | https://usewisp.io/booking |
| **Wisp Embed** (SDK, React panel, MCP/Client Tools, per-customer private memory; open-source repo AGPL-3.0) | Platforms in payments/fintech, HR/payroll, health, legal, tax | **Sales/developer-led: Book a demo, scoped integration** | Not public | https://usewisp.io/embed ; docs https://docs.embed.usewisp.io ; https://github.com/ConfidentialCrabComputing/wisp-embed |

### 2.1 Company snapshot (public sources)
| Item | Finding | Source |
|---|---|---|
| Product | Desktop app (macOS, Linux, Windows) + Wisp Runtime (CLI/service on macOS/Linux) | https://usewisp.io/runtime ; Windows desktop launch post by CEO, 2026-10-16: https://www.linkedin.com/posts/ncerovac_wisp-is-available-on-windows-as-of-today-activity-7516850897683980289-OWJv |
| Architecture | Local agent + encrypted local storage; Wisp Proxy/anonymizer and LLMs in Intel TDX TEEs (Phala, Tinfoil fallback); attestation re-checked every 15 min; on mismatch nothing is sent | https://docs.usewisp.io/how-it-works/tee |
| Features | Chat & workspace, agent with approvals, skills, connectors (Gmail, Calendar, Drive, MCP), private web search via Brave, notetaker (on-device Whisper), schedules, Telegram/Slack, Hermes integration | https://usewisp.io/ ; https://usewisp.io/transcripts ; https://usewisp.io/blog/wisp-for-hermes-keep-your-model-protect-your-mc-ps |
| Pricing | Free $0, Starter $20/mo, Professional $50/mo (3x Starter limits), Max $200/mo (5x Professional); plan windows daily/weekly/cycle + prepaid usage credits; per-token prices published | https://usewisp.io/ ; https://docs.usewisp.io/billing |
| Timeline | Waitlist opened 2026-07-06; public launch 2026-08-14; Windows 2026-10-16; Runtime + Hermes posts 2026-11-26 | CEO LinkedIn posts (waitlist: https://www.linkedin.com/posts/ncerovac_for-the-past-5-months-a-group-of-security-activity-7479899906329985024-exIZ ; launch: https://www.linkedin.com/posts/ncerovac_had-enough-of-watching-you-leak-your-data-activity-7494047278081593344-uDfl); blog sitemap https://usewisp.io/sitemap.xml |
| Team | ~5 people, Serbia and Georgia; founders with Lido Finance background | LinkedIn company page: https://linkedin.com/company/usewisp |
| Content | Blog with how-tos, explainers, one SEO-style guide ("Is ChatGPT safe?") | https://usewisp.io/blog/is-chatgpt-safe |

### 2.2 True alternatives (what users would do without Wisp)
1. **Mainstream assistants with privacy settings** - ChatGPT, Claude, Gemini (turn off training, temporary chats, enterprise plans). Wisp's own comparison targets these.
2. **Attested-enclave private chat apps** - Maple AI (maple.ai) and Confer (Moxie Marlinspike). Per Maple's own comparison (checked 15 Oct 2026): Maple Free / Pro $20/mo on web, iOS, Android, desktop and API; Confer 20 messages/day free, $34.99/mo, web + iOS. Source: https://maple.ai/blog/best-private-ai-chat-apps (competitor-authored - verify on vendor pages before publishing).
3. **Enclave inference APIs** - Tinfoil, Privatemode (Edgeless Systems); primarily developer/API-first (same source; scorecards: https://isitprivate.ai/ , https://zoan.space/llm-verification/confidential-ai.html).
4. **"No-logs" / proxy privacy assistants** - Proton Lumo, Venice, Duck.ai, Brave Leo (operator or proxy trust model, per Maple's classification above).
5. **Local models** - Ollama/LM Studio etc. (fully local; Wisp's FAQ argues local models are smaller/slower: https://usewisp.io/private-ai).
6. **Cloud/bot notetakers** (for the transcripts use case) - Granola, Otter and similar (Wisp's /transcripts page positions against "bot notetakers" and "cloud notetakers").
7. **Do nothing / don't use AI on sensitive data** - common in legal, finance, health; the real competitor for regulated professionals.

### 2.3 Search demand (Ahrefs, US, pulled 2026-12-07 - estimates)
| Keyword | Volume/mo | KD | CPC (USD) | Note |
|---|---|---|---|---|
| chatgpt alternative | 23,000 | 11 | 1.10 | Broad; comparison content |
| private ai | 5,700 | 6 | 1.50 | Core category term, very low KD |
| is chatgpt safe | 5,200 | 12 | 0.01 | Wisp already has a guide |
| private llm | 2,100 | 26 | 2.50 | More technical/B2B |
| ai privacy | 1,800 | 42 | 6.00 | Harder |
| chatgpt privacy | 700 | 8 | 0.04 | |
| is claude safe | 500 | 3 | 3.00 | Easy "is X safe" series |
| confidential ai | 350 | 24 | 5.00 | Precise category term |
| local ai assistant | 150 | 12 | 1.90 | |
| venice ai | 105,000 | 26 | 0.90 | Competitor brand (large) |
| lumo ai | 5,400 | 48 | 0.03 | Competitor brand |
| maple ai | 1,600 | 3 | 3.00 | Competitor brand |
| confer ai | 300 | n/a | 2.50 | Competitor brand |
| granola ai | 34,000 | 5 | 3.50 | Notetaker incumbent brand |
| ai note taker | 16,000 | 3 | 3.50 | Notetaker category |
| granola alternative / otter ai alternative | 200 / 150 | 1 / 4 | 3.00 / 4.00 | High-intent switchers |
| ai for lawyers / chatgpt for lawyers | 1,700 / 450 | 25 / 8 | 8.00 / 9.00 | Regulated-profession demand |
| hipaa compliant ai | 1,100 | 46 | 9.00 | Requires BAA - not ready |
| hermes agent / openclaw security | 67,000 / 2,900 | 75 / 42 | 2.00 / 0.90 | Agent-ecosystem demand |

### 2.4 Wisp's current search footprint (Ahrefs, 2026-12-07, estimates)
- Domain Rating 14; **1 organic keyword, ~39 organic visits/month**.
- **Paid search active**: 36 paid keywords, ~871 est. paid visits/month across 10 landing pages. Top paid page `/transcripts` (21 keywords, top keyword "granola ai", ~734 visits), then `/private-ai` (top "private ai", ~88) and `/de/private-ai` (top "ki datenschutz", ~46) - i.e., Wisp is testing a notetaker wedge and a DACH angle.
- Benchmarks (organic visits/month est.): privatemode.ai ~1,859; confer.to ~646; maple.ai ~129 (likely understated - possible recent domain change; verify).

**Deterministic readiness check** (`scripts/ai_readiness_check.py https://usewisp.io --pages 4`, 2026-12-07, re-run 2026-12-14, Sourced/High, same result): robots.txt allows every listed crawler under `User-agent: *` except `/keystatic` and `/api/` (discovery, user-triggered fetch and training tokens are not separated yet — decide that on purpose); sitemap.xml has 22 URLs with `lastmod`; **no llms.txt**, which is not a Google defect; the 4 pages checked (/, /embed, /blog, /runtime) are server-rendered with one H1 and a meta description each; **none has JSON-LD**; the homepage has **no canonical tag**. Flags to review: a canonical on the homepage, and Organization + SoftwareApplication schema if it matches visible content (rich results, not a requirement for AI Overviews).

### 2.5 AI-answer & third-party landscape
- Wisp was **not mentioned** (text search of the page, 2026-12-07) in: Maple's "Best Private AI Chatbot and Assistant Apps in 2026" (https://maple.ai/blog/best-private-ai-chat-apps), isitprivate.ai's 25-setup landscape (https://isitprivate.ai/), locul.ai's private AI chat guide (https://locul.ai/guides/private-ai-chat), and zoan.space's 21-provider confidential-AI scorecard (https://zoan.space/llm-verification/confidential-ai.html).
- These pages are the kind of sources assistants cite for "best private AI" questions. Absence here is a recommendation gap, which is separate from whether Wisp's own pages get cited. **Next step:** run the stable 30-prompt panel (Section 6.3) and log cited vs recommended. Do not publish a self-ranked "best private AI" list as the fix.

### 2.6 Key insights
1. **Category demand is real and uncontested in SEO** - "private ai" (5.7K, KD 6), "is chatgpt safe" (5.2K, KD 12), "chatgpt alternative" (23K, KD 11) have low difficulty, and Wisp has essentially no organic presence -> **SEO/AEO is the highest-leverage, compounding channel** -> launch a comparison/answer-page program in month 1.
2. **Invisible in the scorecards that shape AI answers** -> AI assistants are unlikely to recommend Wisp -> get audited/listed by isitprivate.ai, zoan.space, locul.ai and similar; publish material they need (open builds, attestation docs, threat model).
3. **Wisp's differentiation vs other enclave apps is the *agent*, not the chat** - Maple/Confer are positioned as private chat; Wisp has a local agent with files, connectors, skills, schedules, notetaker and runtime/Hermes integration -> **frame Wisp as the "private AI agent", not another private chatbot.**
4. **Trust claims must stay ahead of skeptics** - the FAQ says attestations verify against "published, open-source binaries", while the TEE doc says "We'll open-source it soon"; homepage model names differ between sections (e.g., GLM 5.2 vs 5.3) -> technical audiences notice -> align copy with docs and ship open-source builds before heavy PR.
5. **Paid search is already the main traffic source and leans on a competitor brand** ("granola ai") -> verify conversion quality and trademark-policy risk before scaling; shift budget to category and "alternative" terms if CAC is not better.

6. **Search alone cannot carry Desktop revenue in 90 days (new, from sizing).** See 2.7. -> Use search as the compounding asset and learning engine, but monetise through Teams (higher value per account) and keep Embed on a founder-led track.

### 2.7 Market-quality gate and search-led sizing (new in v1.1)
- **Gate:** the problem (confidential data leaking via AI) is *large* when it happens and *frequent* for heavy AI users -> best quadrant (Assumed, Medium; confirm in interviews). Weak spot: individual consumers (small, infrequent perceived problem) -> deprioritised.
- **Market definition:** private AI agent for confidential work, US/EU English-speaking professionals and companies; self-serve $20-200/month; Teams/Embed priced per account (unknown).
- **Search-led SOM for Desktop, category terms only** (Ahrefs US, 2026-12-07): private ai 5,700 + private llm 2,100 + chatgpt privacy 700 + confidential ai 350 + private ai chat 100 = **8,950 searches/month** (Sourced, Medium; terms may overlap).
  - Page-one click share 5-15% (Assumed) -> **~450-1,340 visits/month**.
  - Visit -> signup 3-8% (Assumed) -> **~13-107 signups/month**.
  - Free -> paid 2-5% (Assumed) -> **~0.3-5 new paid users/month** (about $6-250 new MRR/month at $20-50).
- **Implication:** category terms are cheap to rank for but small; they will not move revenue within 90 days. Broader demand ("chatgpt alternative" 23,000; "ai note taker" 16,000; "granola ai" 34,000) is larger but less qualified; agent-ecosystem demand ("hermes agent" 67,000) is high-difficulty. **Decision:** keep the SEO/AEO program (it compounds and shapes AI answers) but weight the 90-day revenue plan to Teams pilots and Embed conversations, and measure activation, not traffic. All funnel rates are placeholders until Wisp shares data (Gap).

---

## 3. Customers: ICP & JTBD

### 3.1 Segment scorecard (Hypothesis - validate with 10 user interviews + signup survey)
| Criterion (weight) | A. Technical operators: founders/execs & engineers using AI agents (crypto/security-minded tech first) | B. Small professional firms: lawyers, accountants, consultants | C. Agent builders (Hermes/OpenClaw users) protecting keys & accounts | D. Privacy-conscious individuals (health, finance, personal) | E. Journalists / researchers |
|---|---|---|---|---|---|
| Pain intensity (25%) | 4 | 5 | 4 | 3 | 5 |
| Ability to pay (20%) | 5 | 4 | 3 | 2 | 2 |
| Reachability (20%) | 5 (founders' network, X, GitHub, crypto) | 3 (associations, slower) | 5 (plugin, GitHub, Discord) | 3 | 3 |
| Speed to value (15%) | 5 | 3 (needs DPA/admin/trust) | 4 | 4 | 4 |
| Competitive intensity, 5=low (10%) | 4 | 3 | 5 | 2 | 4 |
| Word-of-mouth / strategic fit (10%) | 5 | 3 | 4 | 3 | 3 |
| **Weighted (1-5)** | **4.7** | **3.7** | **4.1** | **2.9** | **3.6** |

**Additional segments from the product-line inventory (Assumed, to validate):** F = security-conscious teams of 20-500 people (law, finance, consulting, crypto) where a security lead must approve AI -> buyer of **Wisp for Teams**; G = product/engineering leads at platforms holding sensitive customer data (fintech, HR/payroll, health, legal, tax) -> buyer of **Wisp Embed**. Both are scored qualitatively as high pain and ability to pay, but slower to reach and to prove (security review, pilot). They stay on the list (Gap: no proof yet) and are worked as separate tracks.

**Beachhead for the self-serve engine (segment + use case): A (technical operators) using AI on confidential material - code, cap tables, board decks, contracts and calls - with C as a tightly linked sub-segment** (many are the same people). **Next segment: B/F (professional firms and security-led teams) via Wisp for Teams** - the demo-led offer already exists; what is missing is a public pilot path, a security/DPA page and Teams pricing.

### 3.2 ICP card - Technical operator (beachhead)
- **Who:** founders, C-level and senior engineers at 5-200-person tech companies, over-indexed in crypto/web3, fintech, security and AI-native startups; heavy daily AI users; macOS/Linux.
- **Triggers:** a leak/court-order headline (e.g., the OpenAI log-preservation orders Wisp cites), company policy banning pasting code/contracts into ChatGPT, fundraising/board prep, setting up an always-on agent with access to email/Telegram/bank data.
- **Jobs:** use frontier-grade AI on confidential material (code, cap tables, board decks, contracts, calls) without creating a data trail; run agents with account access safely.
- **Current alternatives:** ChatGPT/Claude with training off; local models; not using AI for sensitive work; Granola/Otter for calls.
- **Pains:** policy-based privacy they can't verify; agent tokens in plain-text `.env`; local models too weak.
- **Buying process:** individual purchase on card; may expense; later pulls teammates.
- **Where they are:** X, Hacker News, GitHub, Reddit (r/LocalLLaMA, r/privacy, r/selfhosted), crypto communities and conferences, Phala/TEE ecosystem, founder newsletters, AI assistants themselves.
- **Disqualifiers:** need GPT/Claude-specific models; need mobile-first; need HIPAA BAA today.

### 3.3 JTBD statements
- *When I need to analyze a confidential document (contract, cap table, board deck), I want to use a strong AI model without anyone being able to read or keep it, so I can move fast without creating legal or competitive risk.*
- *When I give an AI agent access to my email, Telegram or financial accounts, I want the keys and data to stay out of reach of the model provider and prompt injections, so I can automate my life without fearing a leak.*
- *When I'm on a sensitive call (board, investor, legal, HR), I want accurate notes and action items without a bot joining or audio leaving my laptop, so I can keep privileged conversations privileged.*

**Four forces:** Push - leak headlines, policies banning ChatGPT for sensitive work, plain-text agent secrets. Pull - same workflow as ChatGPT/Claude plus verifiability. Anxiety - "are open models good enough?", "is TEE really secure?", "a 5-person startup holding my data?" (answer: it doesn't hold it - local storage). Habit - existing ChatGPT/Claude history, projects and custom GPTs.

---

## 4. Positioning & messaging

### 4.1 Positioning canvas
| Component | Answer | Evidence |
|---|---|---|
| True alternatives | ChatGPT/Claude/Gemini with privacy settings; private chat apps (Maple, Confer); local models; not using AI on sensitive data | Section 2.2 |
| Unique attributes | (1) Local agent with files/connectors/skills/schedules + approvals, (2) LLM and anonymizing proxy in attested TEEs, nothing sent if attestation fails, (3) local encrypted storage - no server-side chats, (4) on-device notetaker, no meeting bot, (5) CLI/runtime + Hermes integration | Docs & site |
| Value | Use AI on your most sensitive work and accounts; privacy you can verify instead of trust; nothing to subpoena or leak | Site, blog |
| Proof | Live attestation in Verification Center; published token prices; docs on limits ("what is not covered by attestation") - **to add:** open-source builds, third-party audit, reproducible builds | https://usewisp.io/blog/check-wisp-s-receipt-in-the-verification-center ; https://usewisp.io/runtime |
| Who cares most | Technical operators with confidential data (beachhead), then professional firms | Section 3 |
| Category | **Private AI agent** (sub-frame of "AI assistant/agent"; avoids crowding into "private chat") | Insight 3 |
| Trend | Agents gaining account access + repeated AI data exposures/court orders -> privacy must be verifiable, not promised | Wisp blog sources; Elena Verna on agents as users |
| Who sees it / who chooses | Desktop: the user. Teams: security/IT chooses for employees. Embed: inside the host product (H1, 2026-12-14). Notetaker: user chooses, inside a commodity category | Live pages; v1.2 check |

**Positioning statement:** For founders and engineers who want to use AI on confidential work, Wisp is a private AI agent that works on your files, calls and accounts while keeping everything encrypted on your machine and processing prompts only inside verified sealed hardware. Unlike ChatGPT or Claude, nobody - not even Wisp - can read, store or train on your data; unlike private chat apps, Wisp actually does the work.

**Canonical one-liner (site, LinkedIn, directories, press, AI answers):** *Wisp is a verifiably private AI agent for confidential work - nobody, including Wisp, can read, store or train on your data.*

**Trade-offs (what Wisp chooses not to be):** not GPT/Claude-quality-guaranteed (open-weight models only), not mobile-first, not HIPAA/BAA-ready today, not the cheapest private chat. **Stress-test (v1.1, consistency re-checked 2026-12-14):** *Copy test* - Maple and Confer can both claim "nobody can read your chats", so the agent + local-first + notetaker + runtime combination must carry the differentiation (pass, if the agent frame is used). *Proof test* - differentiators are verifiable via the attestation view; "open-source binaries" is **not yet fully backed** by the docs ("we'll open-source it soon") -> fix before PR. *Consistency* - homepage copy names "GLM 5.2" in one section and "GLM 5.3" in the model list (Sourced, fetched 2026-12-07; not re-fetched line by line on 2026-12-14). Title tag and H1 differ (see the v1.2 check). Embed's one-liner has to be written for the host's buyer, not reused from Desktop.

### 4.2 Messaging house
- **Value proposition:** "AI for things you can't afford to leak" (keep - it's strong and specific).
- **Pillar 1 - Does the work, privately.** Local agent that reads your files, uses your tools and runs your skills, with your approval. Proof: approval prompts, audit log (`wisp audit`), skills/connectors demo.
- **Pillar 2 - Private by architecture, verifiable by you.** Prompts processed only inside attested TEEs; if the receipt doesn't match, nothing leaves your machine. Proof: Verification Center, published measurements, (add) open-source builds + audit.
- **Pillar 3 - Nothing to leak, nothing to subpoena.** Chats, memory and tokens stored encrypted locally; no server-side history. Proof: architecture docs; contrast with documented incidents (cite primary sources, as the "Is ChatGPT safe?" article does).
- **Objections:** "Open models aren't as good" -> task-based model picker + benchmarks on real tasks; "TEE isn't perfect" -> honest threat model (Wisp's TEE doc already says nothing is trust-free); "Small startup" -> local-first means Wisp doesn't hold your data; "I need GPT/Claude" -> Hermes integration lets you keep your model and route private tasks to Wisp.
- **Words to use:** verifiable, sealed hardware, receipt, nothing leaves your machine, private agent. **Avoid:** "100% secure", "unhackable", unverified incident claims.

### 4.3 Hero options (A/B test)
- A (current, keep as control): "AI for things you can't afford to leak" / "Verifiably private intelligence that lets nobody (even Wisp) read, store or train on your data."
- B (agent frame): "The private AI agent for confidential work" / "Works on your files, calls and accounts. Nobody - not even Wisp - can read, store or train on any of it. Verify every request."
- C (switcher frame): "Everything you use ChatGPT for. Nothing it can see." / "Same workflow, open frontier models in sealed hardware, chats only on your machine."
- **Fix before testing:** align model names across homepage sections and with docs; align "open-source binaries" claim with actual release status; replace the "We literally don't know" testimonials joke with verifiable proof (GitHub stars, attestation counts, public reviews, named early users who opt in) - keep the humor as a sub-element.

---

## 5. Pricing & packaging

**Current:** Free / Starter $20 / Professional $50 / Max $200 per month; allowances in daily/weekly/cycle windows; prepaid credits for overage and terminal/API/Hermes runs; per-model token prices published (https://docs.usewisp.io/billing).

**Assessment**
- Price points align with the market: $20 matches Maple Pro and mainstream assistant entry tiers; Confer is $34.99 (per Maple's comparison - verify).
- Value metric (usage allowance + credits) fits inference economics.
- Gaps: no standalone `/pricing` page (returns 404 - pricing only on homepage), allowances are relative ("3x Starter limits") rather than concrete, no annual option visible, and no public Teams price (Teams is demo-only via /booking; Embed likewise).

**Recommendations**
1. Create `/pricing` with concrete allowance examples (e.g., "about N long chats or N hours of call notes per week" - derive from real usage data), plan comparison, FAQ, and credits explanation. Also helps SEO/AEO ("wisp pricing", "private ai pricing").
2. **Annual billing** (test a discount band, e.g., 15-20%, Hypothesis).
3. **Wisp for Teams pricing path**: keep demo-led but publish a pilot structure (one team, fixed term) and a starting price band; test per-seat + pooled credits, central billing, admin tool-permission policy, DPA template and security page. Validate with 10 security-led prospects (pilot invoices beat surveys).
4. Keep Free generous enough to experience one "aha" (a verified private chat on a real file + one call summary) - measure activation before tightening.
5. Developer/agent path: highlight credits-only usage for Runtime/Hermes (already supported) in a "For developers" pricing block.

**Experiments:** (1) annual vs monthly default toggle; (2) concrete vs relative allowance copy; (3) 7-day Professional reverse trial for new signups vs Free only. Metrics: free->paid conversion, ARPU, 30-day paid retention.

---

## 6. Channel strategy

### 6.1 Motion & Four Fits
- **PLG** fits Desktop: individual adoption, card payment, $20-200 ACV, fast time-to-value.
- **Sales-assisted** fits Teams (security review, "bring your security lead") and **sales/developer-led** fits Embed (scoped integration, MCP tools mapped with the customer).
- Channel <-> model: low ACV -> no outbound sales team now; channels must be low-CAC and compounding (search, communities, ecosystems, word of mouth).
- Handoff rule (Assumed): a company with 3+ active Desktop users, or a work-domain signup that uses connectors/notetaker 2+ weeks, becomes a Teams lead (PQL). Embed leads come from developer docs/demos, GitHub and founder outreach, not from Desktop.

### 6.2 Bullseye (outer -> inner ring)
| Channel | Idea for Wisp | Ring |
|---|---|---|
| SEO | Comparison/alternative/"is X safe" pages, "private AI for [profession]" pages, /pricing, docs | **Inner** |
| AEO/GEO | Listicle & scorecard inclusion, entity consistency, Reddit/YouTube citations | **Inner** (with SEO) |
| Existing platforms / BD | Hermes plugin (exists), OpenClaw/other agent integrations, MCP directories, Phala ecosystem co-marketing, GitHub | **Inner** |
| Community building | Discord/Telegram for power users; skill-sharing gallery | Middle |
| Unconventional PR / engineering as marketing | Public "AI data exposure tracker" (sourced incidents), attestation verifier tool | Middle -> fold into Inner #3 |
| PR / speaking | Founder talks at crypto/security/AI events; privacy & tech press; Serbian tech media (e.g., Startit) for hiring/brand | **Inner** (with founder content) |
| Content marketing | Founder-led X/LinkedIn; technical deep-dives on TEE limits | **Inner** |
| SEM | Category + alternative terms; review competitor-brand bidding | Middle (keep testing) |
| Targeting blogs / newsletters | Privacy, AI-agent and founder newsletters (sponsorships) | Middle |
| Affiliate | Creator/affiliate program for AI-tool YouTubers. v1.2 fit test: fails as a primary channel for the lawyer beachhead (cannot show real client work). Synthetic founder demo only, after "how did you hear about us?" is in signup | Middle |
| Social & display ads | Retargeting only | Outer |
| Email | Onboarding + lifecycle (activation, upgrade, win-back) | Supporting (not acquisition) |
| Viral | Shareable "verification receipt"; referral credits | Middle |
| Sales | Demo-led for Teams and Embed (book-a-demo exists); founder-led outbound to 20 target accounts per line | Middle (new in v1.1) |
| Offline ads, trade shows, offline events | Not now | Outer |

**Inner-ring tests (weeks 2-8):**
1. **SEO + AEO program** - success: a few strong pages indexed (not a URL per query variant), Wisp **recommended** (not only cited) on ≥2 assistants in the private-AI cluster, measurable non-branded clicks and assistant referrals by day 90 (baselines first, including Search Console generative AI once access exists).
2. **Agent ecosystems & dev communities** - success: Hermes/OpenClaw-driven signups tracked via UTM/ref codes; a Show HN for Wisp Runtime; target cost per activated user below paid search (measure both).
3. **Founder-led content + verifiable-privacy PR** - success: share of signups citing founder/X/LinkedIn/press in "how did you hear"; inclusion in at least 2 third-party privacy reviews.

### 6.3 SEO / GEO / AEO plan
**Question set (30 prompts, run monthly, 3 runs each, ChatGPT / Perplexity / Gemini / Google AI Mode / Claude):** examples - "What is the most private AI assistant?", "Private alternative to ChatGPT for confidential documents", "Is ChatGPT safe for client contracts?", "Is Claude safe for company code?", "Maple AI vs Confer vs Wisp", "AI notetaker without a bot that keeps audio on my device", "How do I use AI agents without leaking API keys?", "Private AI for lawyers", "What is a TEE in AI and which apps use it?", "Best Granola alternative for confidential calls", plus German variants ("KI Datenschutz Alternative zu ChatGPT").

**Query fan-out clusters (sections on strong pages, not a URL per variant):** for "most private AI assistant" cover definition (what is a TEE / attestation), alternatives (Maple, Confer, local models), price, safety/risk ("is ChatGPT/Claude safe for client contracts"), how-to (verify a receipt, connect Gmail privately), regulated-profession variants (lawyers, accountants), and objections (open-model quality, startup trust). Put each sub-question in a section of a page that states a fact only Wisp can state. A thin "private AI for [profession]" template does not ship. Keep this prompt list stable and log cited vs recommended separately. Comparison pages name the alternative's real strength, then the job where Wisp is the better fit, so the page is not only a list of better-known names.

**On-site pages (priority order):**
1. `/pricing` (concrete allowances, FAQ)
2. Comparison hub + pages: Wisp vs ChatGPT, vs Claude, vs Maple, vs Confer, vs Lumo, vs Venice, vs local models (fair, sourced, dated tables)
3. "Is X safe?" series: Claude, Gemini, Copilot, Granola/Otter (template = existing ChatGPT article with primary-source citations)
4. Use-case/profession pages: private AI for lawyers, accountants, founders/board prep, journalists, developers (code)
5. Notetaker: "private AI notetaker", "Granola alternative for confidential calls", "AI notetaker without bot"
6. Agents: "How to secure Hermes/OpenClaw agents", "keep MCP keys out of your agent's .env"
7. Glossary/explainers: TEE, attestation, TEE vs FHE (already in docs - surface on main domain), "what is private AI"
8. Technical SEO: blog/docs are already server-rendered (re-checked 2026-12-14). Add Organization + SoftwareApplication structured data where it matches visible content (rich results, not an AI-Overview requirement). One canonical one-liner across title, H1, docs and profiles. Crawler access is already open under `User-agent: *` except `/keystatic` and `/api/`; decide training tokens (`GPTBot`, `ClaudeBot`, `Google-Extended`) separately from search-discovery bots before changing that. Do not add llms.txt for Google.

**Off-site:** request inclusion/review on isitprivate.ai, zoan.space scorecard, locul.ai, privacy-tool directories and "best private AI" listicles; publish attestation verification guide for reviewers; YouTube demo ("verify Wisp's receipt in 60 seconds"); authentic founder participation on Reddit/HN; G2/Product Hunt/AlternativeTo profiles.

**Measurement:** stable prompt panel with cited / mentioned / recommended and the run count; AI referral sessions from non-Google assistants (GA4 channel group — Wisp's privacy stance: prefer privacy-friendly, cookieless analytics on the marketing site and state it publicly); once Search Console access exists, Generative AI clicks, impressions and CTR, read with the Web report (do not subtract AI from Web on country or device rows). Non-branded clicks. Search Console figures are a **Gap** in this draft.

### 6.4 Paid search (keep, restructure)
- Audit current campaigns: conversion rate and cost per activated user by landing page (`/transcripts`, `/private-ai`, `/de/private-ai`).
- Competitor-brand terms ("granola ai") can drive volume but often low intent for *private* needs; test "granola alternative", "private ai notetaker", "otter ai alternative" (higher intent, low volume) and category terms ("private ai", "confidential ai", "chatgpt privacy").
- Kill/scale rule: scale ad groups whose cost per activated user is ≤ the blended target after 4 weeks; pause the rest.

---

## 7. Launch & 90-day plan (start Mon 2026-12-14)

Launch moment: **"Wisp Runtime + verifiable builds" launch week** in late January 2027 (Tier 1): open-source/reproducible build release + Show HN + Product Hunt + comparison hub + founder posts. Avoid launching during Dec 24 - Jan 7 holidays.

### Days 1-30 (2026-12-14 -> 2027-01-12): Foundation & quick wins
| Week | Workstream | Task | Owner | KPI / done when |
|---|---|---|---|---|
| 1 | Discovery | 10 user interviews (5 paid, 5 churned/free), signup "how did you hear / what will you use Wisp for" survey | Wisp + Sygnific | ICP confirmed or revised |
| 1 | Tracking | Privacy-friendly analytics events: signup, first verified chat, first file/agent task, first call summary, upgrade; UTM + ref codes for communities/partners | Wisp | Baselines visible |
| 1 | AEO | Run 30-prompt panel (baseline) | Sygnific | Share of AI voice baseline |
| 2 | Messaging | Align homepage claims with docs (model names, open-source status); finalize positioning doc | Wisp + Sygnific | Approved |
| 2 | SEO | Publish `/pricing`; technical SEO fixes; structured data | Wisp | Indexed |
| 3 | SEO | Comparison hub + 3 pages (vs ChatGPT, vs Maple, vs Confer) | Sygnific | Live, indexed |
| 3 | Off-site | Outreach to isitprivate.ai, zoan.space, locul.ai + 10 listicle authors | Sygnific | Replies logged |
| 4 | Ecosystem | Hermes/agent-security guide + OpenClaw integration scoping; MCP directory listings | Wisp | Listings live |
| 4 | Paid | Paid-search audit + restructure | Sygnific | New structure live |
| 2 | Teams | Add a public pilot page and security/DPA page to /booking flow; define PQL rule and handoff | Wisp | Page live; PQL list weekly |
| 3 | Embed | Founder-led outreach to 20 platforms in fintech/HR/health/legal/tax using the live demos as the opener; log replies | Wisp | Reply rate + demos booked |

### Days 31-60 (2027-01-13 -> 2027-02-11): Launch & learn
| Week | Workstream | Task | Owner | KPI |
|---|---|---|---|---|
| 5 | Proof | Release open-source/reproducible builds + verification guide; commission or schedule third-party review | Wisp | Public repo + guide |
| 5 | SEO | "Is X safe?" series (Claude, Gemini, Granola) + 2 profession pages | Sygnific | Live |
| 6 | Launch | Launch week: Show HN (Runtime), Product Hunt, founder posts, newsletter sponsorship test, YouTube demo | Wisp + Sygnific | Signups, activation |
| 7 | Community | Skill-sharing gallery / Discord pilot | Wisp | Weekly active members |
| 8 | AEO | Re-run prompt panel; second outreach wave | Sygnific | Citations gained |
| 8 | Pricing | Launch annual billing test | Wisp | Annual mix |

### Days 61-90 (2027-02-12 -> 2027-03-14): Double down
| Week | Workstream | Task | Owner | KPI |
|---|---|---|---|---|
| 9-10 | Scale | Double down on best inner-ring channel; cut weakest | Wisp + Sygnific | Cost per activated user |
| 10 | Teams / next segment | 10 security-led discovery calls; Teams pilot pricing test | Wisp | Pilot LOIs |
| 11 | SEO | Notetaker + agent-security cluster pages | Sygnific | Indexed |
| 12 | Review | Quarterly review; plan v2 | All | Approved |

---

## 8. Metrics & governance

**North Star (Hypothesis):** *Weekly active verified users* - users with ≥3 private sessions (chat, agent task or call summary) in the week.

| Stage | Metric | Source | Baseline | Day-90 target |
|---|---|---|---|---|
| Awareness | Share of AI voice: cited / mentioned / recommended (stable 30 prompts x 5 assistants, several runs) | Prompt panel | Week 1 run | Provisional - set after baseline; aim: recommended, not only cited, in the "private AI" cluster on ≥2 assistants |
| Awareness | Google generative AI clicks, impressions, CTR | Search Console | No access (Gap) | Set after access; do not add on top of Web clicks |
| Awareness | Non-branded organic clicks | GSC | Week 1 | Set after 30 days |
| Acquisition | Signups by source (incl. AI referrals, communities, ref codes) | Analytics + survey | Week 1-2 | Set after 30 days |
| Activation | % signups with first verified chat on a file or first call summary within 7 days | Product events | Week 2 | Set after 30 days |
| Conversion | Free->paid within 30 days | Billing | Existing data | Set after 30 days |
| Revenue | MRR, ARPU, annual mix | Billing | Existing data | Set after 30 days |
| Retention | Week-4 retention (free and paid cohorts) | Product events | Existing cohorts | Set after 30 days |
| Efficiency | Cost per activated user by channel | Ads + events | Week 4 | Paid ≤ blended target or cut |
| Referral | Referral/invite rate; reviews on Product Hunt/G2/AlternativeTo | Product/platforms | Week 1 | Set after 30 days |

**Cadence:** weekly 30-min KPI review (Mon); monthly experiment & AEO review; quarterly strategy review (mid-March 2027).

---

### Health scorecard (12 dimensions, scored from public materials only; rationale first)
| # | Dimension | Rationale (Sourced unless stated) | Score |
|---|---|---|---|
| 1 | Positioning clarity | Sharp, repeated "AI for things you can't afford to leak"; different framing per page (desktop vs notetaker vs embed) | 4 |
| 2 | Customer knowledge | Use cases listed; no research or customer language visible (Gap) | 2 |
| 3 | Offer & pricing | Desktop public and clear; Teams/Embed hidden; allowances relative | 3 |
| 4 | Website conversion path | Clear CTAs (download / book a demo); strong proof visuals | 4 |
| 5 | Search & AI visibility | ~39 est. organic visits (Ahrefs, 2026-12-07), absent from third-party scorecards, no schema. Search Console generative AI report not accessible (Gap). Readiness flags unchanged on 2026-12-14 | 1 |
| 6 | Proof & reputation | Attestation is real proof; testimonials intentionally blank; no public reviews found | 2 |
| 7 | Channel fit | Paid search leaning on competitor brand; ecosystem posts started | 2 |
| 8 | Lifecycle & retention | Not observable (Gap) | 1 |
| 9 | Sales / booking process | Book-a-demo page exists for Teams and Embed; process unknown | 3 |
| 10 | Analytics & attribution | Consent-mode gtag present on /booking; setup unknown (Gap) | 2 |
| 11 | Partnerships / ecosystem | Hermes plugin, Phala/Tinfoil infrastructure ties, MCP | 3 |
| 12 | Team & capacity | ~5 people on LinkedIn; capacity unknown | 2 |
Total 29/60 (scored from public materials; shape: strong narrative and product, weak distribution and measurement).

## 9. Risks, assumptions & open questions
| Assumption / risk | Impact | Test / mitigation | Owner |
|---|---|---|---|
| Beachhead A converts better than professional firms | High | Interviews + source/segment tagging in signup survey | Wisp |
| Open-weight models are "good enough" for beachhead tasks | High | Task-level satisfaction survey; model picker guidance content | Wisp |
| Trust gap from claims ahead of evidence | High | Align copy; ship open builds + third-party review before big PR | Wisp |
| Analytics vs privacy brand tension | Medium | Cookieless/privacy-friendly analytics, publicly documented | Wisp |
| Competitor-brand paid search policy/conversion risk | Medium | Audit; shift to alternative/category terms | Sygnific |
| Regulated buyers need DPA/BAA/SOC 2 | Medium | Team plan roadmap; do not target HIPAA terms until ready | Wisp |
| Larger players (Maple, Proton, mainstream assistants) copy agent features | Medium | Speed on agent ecosystem + proof; community moat | Wisp |

**Open questions for Wisp:** current user/paid counts and retention; activation event definition; paid-search conversion data; open-source release timeline; target geographies (US vs EU/DACH vs Serbia/region); which of Desktop / Teams / Embed is the revenue priority and what each earns today; Teams and Embed pricing and pilot terms; appetite to publish them; budget and in-house capacity for content.

## 10. Sources
- Wisp site & docs: https://usewisp.io/ ; https://usewisp.io/private-ai ; https://usewisp.io/transcripts ; https://usewisp.io/runtime ; https://docs.usewisp.io/ ; https://docs.usewisp.io/how-it-works/tee ; https://docs.usewisp.io/billing ; https://usewisp.io/blog/is-chatgpt-safe ; https://usewisp.io/blog/wisp-for-hermes-keep-your-model-protect-your-mc-ps ; https://usewisp.io/sitemap.xml (all accessed 2026-12-07)
- LinkedIn: https://linkedin.com/company/usewisp ; CEO posts linked in 2.1 (accessed 2026-12-07)
- Competitor/landscape: https://maple.ai/blog/best-private-ai-chat-apps ; https://isitprivate.ai/ ; https://locul.ai/guides/private-ai-chat ; https://zoan.space/llm-verification/confidential-ai.html (accessed 2026-12-07)
- Ahrefs API: site-explorer-metrics, domain-rating, paid-pages (usewisp.io, maple.ai, confer.to, privatemode.ai); keywords-explorer-overview (US) - pulled 2026-12-07
- Frameworks: see `references/sources.md` (v1.2 adds Google's generative-AI guide and Search Console reports, MKT1 invisibility, Gamma's creator fit test)
- Readiness re-run: `scripts/ai_readiness_check.py https://usewisp.io --pages 4` on 2026-12-14
