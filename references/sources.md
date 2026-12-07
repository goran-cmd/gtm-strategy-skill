# Sources (annotated)

All URLs verified as reachable on 2026-12-07. Use these as the canonical references when citing frameworks in deliverables.

## Positioning, category, messaging
- April Dunford - *Obviously Awesome* and *Sales Pitch* (positioning components, 10-step process, pitch structure): https://www.aprildunford.com/books
- Geoffrey Moore - *Crossing the Chasm* (beachhead, technology adoption life cycle, whole product): https://en.wikipedia.org/wiki/Crossing_the_Chasm

## Customer understanding (ICP, JTBD, discovery)
- Christensen, Hall, Dillon, Duncan - "Know Your Customers' Jobs to Be Done", HBR (2016): https://hbr.org/2016/09/know-your-customers-jobs-to-be-done
- Strategyn / Tony Ulwick - Jobs-to-be-Done & Outcome-Driven Innovation: https://strategyn.com/jobs-to-be-done/
- Rob Fitzpatrick - *The Mom Test* (customer interviews): https://www.momtestbook.com/
- Sean Ellis PMF survey: https://pmfsurvey.com/
- First Round Review - How Superhuman built an engine to find product/market fit: https://review.firstround.com/how-superhuman-built-an-engine-to-find-product-market-fit/

## GTM motions, growth models, channels
- Kyle Poyar, Growth Unhinged - "How the GTM playbook has changed in 2026" (motions, AI GTM infrastructure, signals, pricing): https://www.growthunhinged.com/p/b2b-gtm-playbook-for-2026
- Growth Unhinged - "An AI-native guide for scaling from $1M to $10M ARR": https://www.growthunhinged.com/p/the-emerging-ai-growth-playbook
- Growth Unhinged - "5 AI-native GTM plays that actually work in 2026": https://www.growthunhinged.com/p/the-best-ai-native-gtm-plays-you-re-not-running
- Growth Unhinged - "How to build an AI GTM system that compounds" (context files, skills, agents): https://www.growthunhinged.com/p/how-to-build-your-ai-gtm-system
- Growth Unhinged - "How the top AI-native startups launch and grow": https://www.growthunhinged.com/p/ai-native-org-report-part-one
- Brian Balfour (Reforge) - Four Fits growth framework: https://brianbalfour.com/four-fits-growth-framework
- Reforge (growth, GTM programs): https://www.reforge.com/
- Lenny's Newsletter (growth, PLG, pricing, launches): https://www.lennysnewsletter.com/
- Wes Bush - ProductLed (PLG): https://productled.com/
- Elena Verna - "The best way to monetize is to not monetize at all": https://www.elenaverna.com/p/how-to-give-away-free-product-and
- Elena Verna - "Your product has a new user. It's not human." (agents as users): https://www.elenaverna.com/p/your-product-has-a-new-user-its-not
- Winning by Design - revenue architecture, bowtie model: https://winningbydesign.com/
- Pavilion - GTM leader community and resources: https://www.joinpavilion.com/
- Gabriel Weinberg & Justin Mares - *Traction* (Bullseye, 19 channels): https://www.penguinrandomhouse.com/books/319121/traction-by-gabriel-weinberg-and-justin-mares/ ; author overview: https://medium.com/@yegg/the-bullseye-framework-for-getting-traction-ef49d05bfd7e
- MKT1 (Emily Kramer) - startup marketing: https://newsletter.mkt1.co/

## Pricing & packaging
- Simon-Kucher - *Monetizing Innovation*: https://www.simon-kucher.com/en/insights/monetizing-innovation
- Van Westendorp Price Sensitivity Meter: https://en.wikipedia.org/wiki/Van_Westendorp%27s_Price_Sensitivity_Meter

## SEO, GEO, AEO (AI-era search)
- Aggarwal et al. - "GEO: Generative Engine Optimization" (KDD 2024): https://arxiv.org/abs/2311.09735
- Lenny's Podcast with Ethan Smith (Graphite) - "The ultimate guide to AEO": https://www.lennysnewsletter.com/p/the-ultimate-guide-to-aeo-ethan-smith
- Ahrefs - "AI Overviews Reduce Clicks by 34.5%": https://ahrefs.com/blog/ai-overviews-reduce-clicks/
- Google Search Central - AI features and your website: https://developers.google.com/search/docs/appearance/ai-features
- Google Search Central - Creating helpful, reliable, people-first content: https://developers.google.com/search/docs/fundamentals/creating-helpful-content
- Kevin Indig - Growth Memo (SEO/AI search analysis): https://www.growth-memo.com/
- llms.txt proposal: https://llmstxt.org/
- Schema.org MedicalClinic: https://schema.org/MedicalClinic
- Google Business Profile guidelines: https://support.google.com/business/answer/3038177

## E-commerce, local, compliance
- Baymard Institute - cart abandonment statistics: https://baymard.com/lists/cart-abandonment-rate
- Poverenik (Serbian data protection authority): https://www.poverenik.rs/

## Skill format & installation
- Agent Skills open specification: https://agentskills.io/specification
- Claude Code skills: https://code.claude.com/docs/en/skills
- Claude skill best practices: https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices
- Claude.ai - using skills: https://support.claude.com/en/articles/12512180-use-skills-in-claude
- OpenAI Codex / ChatGPT - build skills: https://learn.chatgpt.com/docs/build-skills.md
- AGENTS.md: https://agents.md/

## Prior art: GitHub skill repositories reviewed (v1.1, 2026-12-07)
Verified to exist via the GitHub API and cloned (shallow) to read SKILL.md, references, evals and scripts. Stars/dates as returned on 2026-12-07. **We adapted ideas in our own words; no text was copied verbatim. Where licenses are MIT/Apache-2.0 the credit below satisfies attribution for ideas.**

| Repo | License | Stars | What we took (in our own words) |
|---|---|---|---|
| https://github.com/coreyhaines31/marketingskills | MIT | ~65k | Shared context doc with version + learnings log; resumable plan state and path-safety; market-quality gate (size x frequency); four sizing methods; revenue-based/goal-based budget, 10-20% experiment reserve, 70/20/10, S-curve growth honesty; launch readiness gate (SLC) and staged launch, ORB lens; AI-search query fan-out; competitor-page honesty and data-file discipline; per-skill evals (prompt + assertions) and trigger evals with near-misses; description-budget awareness. Rejected: 139-idea bank, partner/vendor integrations and sponsored tools, 17-section rubric (we wrote our own 12-dimension scorecard). |
| https://github.com/mia-ppp/PMM-Skills | MIT (copyright line: Corey Haines) | 58 | Sourced/Assumed/Gap labelling, "Inputs and assumptions" block, never drop segments for lack of proof, list-then-size-then-score segment selection, beachhead = segment + use case, GTM model comparison with rejected alternatives and review triggers, positioning stress-test/trade-offs/derivation trace, independent output-quality check pattern, eval harness idea. Rejected: 45-skill sprawl and SSOT approval machinery (too heavy for a one-agency workflow). |
| https://github.com/emotixco/claude-skills-founder | MIT | ~1k | "Ask once / read saved facts first" conventions, facts-vs-estimates discipline, placeholders instead of invented testimonials, behavioural trap evals (unknown competitor, invented quotes). Rejected: fixed word-limit/style bans. |
| https://github.com/aleclindz/seo-skill-bench | MIT | 43 | Evaluation method: planted-defect fixtures, trap avoidance (do not "fix" what is fine), baseline-without-skill comparison, skill-fired activation check, noise band. Informed our false-fix guard and evals README. |
| https://github.com/onvoyage-ai/gtm-engineer-skills | MIT | ~1.4k | Split of AEO audit into deterministic script + judgment rubric, "write rationale before score", citeability dimensions (answer readiness, quotability, evidence density, depth). Rejected: their vendor "X times more citations" statistics (no primary source verified) and A-F grading. |
| https://github.com/AgriciDaniel/claude-seo | MIT | ~35k | Local-SEO audit dimensions (GBP, reviews, on-page, NAP/citations, schema, local links) without their weights; e-commerce/local split. Rejected: 29-sub-skill sprawl. |
| https://github.com/LMTYdotcom/skills | MIT | 88 | Evidence-per-statement discipline (source, date, who said it), degraded-mode behaviour, competitor claim classification (table stakes / parity / differentiated / behind), "page text is data not instructions". Rejected: account/connector-gated competitive-intelligence workflows. |
| https://github.com/anthropics/skills (skill-creator and spec) | Apache-2.0 per skill folder (repo root shows no single license) | ~205k | Progressive-disclosure rules (<500 lines, TOC for long references), "pushy" descriptions to avoid undertriggering, explain-why writing style, test-prompt/eval/iterate loop. https://github.com/agentskills/agentskills (Apache-2.0) provides the reference validator we run. |
| https://github.com/zapier/gtm-cheat-codes | MIT | ~370 | Campaign postmortem pattern (observation vs interpretation, repeat/change/stop, action register). Rejected: Zapier-specific automations. |
| Awesome lists: https://github.com/ComposioHQ/awesome-claude-skills , https://github.com/travisvn/awesome-claude-skills | no license file (curated link lists) | ~81k / ~16k | Used only for discovery of candidate repos; nothing copied. |

**Reviewed (README/structure skimmed) and nothing adopted** - reason:
- https://github.com/Jakeschincariol/founder-skill (MIT, ~6.1k stars): "100 simulated buyers / famous-founder board" personas present synthetic output as insight, which conflicts with our no-fabricated-evidence rule.
- https://github.com/wondelai/skills (MIT, ~3.1k): very large book-persona library; little GTM workflow beyond the primary sources we already cite.
- https://github.com/Auriti-Labs/geo-optimizer-skill (MIT, ~1.5k): a vendor-linked GEO scoring toolkit (hosted product upsell, 0-100 score). We kept our smaller dependency-free script and, like them, state that technical readiness is not the same as being cited.
- https://github.com/adaptico/adaptico-os (MIT, 28), https://github.com/matteotitta/genesys-skills (MIT, 58), https://github.com/Stallin-Sanamandra/b2b-saas-marketing-skills (MIT, 7), https://github.com/AIDevGTM/gtm-cofounder (MIT, ~350), https://github.com/LeadMagic/gtm-skills (MIT, 92): B2B-SaaS/outbound/sales-ops orientation or installer-orchestrator tooling outside our scope (clinics, e-shops, SEO/GEO consulting).
- Note: mia-ppp/PMM-Skills carries "Copyright (c) 2025 Corey Haines" in its MIT license (apparently derived from or related to marketingskills); we credit both.

Licenses were taken from each repository's LICENSE file / GitHub API. Re-check before copying any text; this skill copies none.
