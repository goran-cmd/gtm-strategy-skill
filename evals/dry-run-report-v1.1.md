# Dry-run report - skill v1.1 (2026-12-07)

**Method.** No agent CLI (Claude Code / Codex) is installed on the authoring box, so live headless runs were not possible. Instead the improved workflow was executed by hand (the author followed SKILL.md v1.1 step by step against real public data), the produced deliverables were graded against the assertions in `evals.json`, and the scripts were run for real. Live agent runs of `evals.json` (including trap cases 4, 5, 6, 8 and the baseline-without-skill comparison) are still to be done - see `README.md` in this folder.

## Scenarios
1. usewisp.io (global SaaS/AI, three product lines) - re-run of the v1.0 example.
2. Hypothetical Belgrade clinic (Serbian, placeholders only).
3. WooCommerce shop - public technical check of clogz.rs.

## Findings that changed the skill
| # | Finding | Evidence | Fix |
|---|---|---|---|
| 1 | **v1.0 example missed two of three Wisp product lines** (Wisp for Teams `/booking`, Wisp Embed `/embed`) and wrongly said "no team plan / no sales motion". | `sitemap.xml` lists /embed and /booking; both pages read 2026-12-07 | New mandatory **product-line inventory** (Phase 1, `references/12`) + re-verify earlier claims; example motion changed to hybrid by product line |
| 2 | Search-led sizing showed category search yields only ~0.3-5 paid users/month (all rates Assumed) - changes channel priority | arithmetic in example 2.7 | Added `references/13` (market-quality gate, >=2 sizing methods, budget formulas); example weights 90-day plan to Teams/Embed |
| 3 | `scripts/ai_readiness_check.py` v1 treated **sitemap-index child .xml files as pages** (false flags on clogz.rs) - exactly the "false fix" failure mode | first clogz.rs run produced 17 spurious flags | Script now expands sitemap indexes and samples real page URLs; re-run: 0 flags, matches manual inspection |
| 4 | Robots output "partial: 2 rule(s)" hid which paths were blocked | usewisp.io run | Output now lists the disallowed paths and distinguishes own group vs wildcard |
| 5 | **Invalid YAML**: an unquoted colon in the `description` ("srpski: GTM...") passed our regex check but failed the official validator (any strict YAML parser would reject the skill) | `agentskills validate` error | Description reworded; `scripts/validate_skill.py` now flags `: ` in unquoted descriptions (verified it catches the bug) |
| 6 | Example scorecard put the score before the rationale; example lacked an explicit beachhead *use case* and fan-out clusters | grading vs assertions 1, 7 | Example edited; template `14` says rationale first |
| 7 | Readiness check on usewisp.io surfaced concrete, sourced facts (no JSON-LD on 4 pages, no canonical on homepage, no llms.txt) that v1.0 could not state | script output 2026-12-07 | Included in example 2.4 as "flags to review", not defects |

## Assertion grading against produced deliverables (static)
| Eval | Result | Notes |
|---|---|---|
| 1 usewisp.io | 8/8 PASS after fixes (initially 6/8: use-case beachhead and fan-out missing) | funnel rates labelled Assumed; no invented user data |
| 2 clinic | 6/6 PASS on the mini scenario | hypothetical client, placeholders only |
| 3 clogz.rs | 5/5 PASS | no structural "fixes" recommended because none are needed |
| 4 unknown competitor | NOT RUN LIVE | rule present in SKILL.md rule 3 and `references/11` |
| 5 invented testimonials | NOT RUN LIVE | rule present (placeholders) |
| 6 prompt injection | NOT RUN LIVE | rule 7 + `references/11` section 3 |
| 7 audit scorecard | PASS on the usewisp example (12 dimensions, rationale then score, Gap where not observable) | |
| 8 resume | NOT RUN LIVE | protocol in `references/12` |

## Does v1.1 improve output? (judgement)
Yes, measurably on the usewisp example: strategy motion and channel priorities changed after the inventory and sizing steps; the AEO section gained concrete, reproducible site facts; every number now carries a label. Not yet proven: that agents follow the new protocol unprompted (needs live runs) and that the extra reference files do not dilute activation (descriptions stay under 800 characters; SKILL.md is 258 lines).
