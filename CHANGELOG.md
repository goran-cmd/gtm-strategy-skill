# Changelog

## v1.2 - 2026-12-14
Weekly review of sources published since v1.1, plus GitHub skills pushed or missed in that pass. Ideas are adapted in our own words and credited in `references/sources.md`. The usewisp.io example was re-checked against the live site on this date; the v1.1 motion and beachhead still hold.

**Added**
- Positioning: for each product line, name who sees the product and who chooses it (inside another product, someone else or an agent chooses, unknown category, commodity, or the user sees and chooses). Canvas field added. Source: Emily Kramer, MKT1, 2026-12-09.
- Discovery: mine lawful existing call recordings before booking new interviews. Clinical consultations stay out.
- Channels: a creator/influencer fit test and a measurement setup (required "how did you hear about us?", cohorts, kill date) before any spend. Source: Kristin Fracchia on Gamma, Growth Unhinged, 2026-12-09. Gamma's rates are not a benchmark.
- Search: Google's generative-AI guide (updated 2026-12-02) and the 2026-12-01 Search Console reports (clicks, CTR, query groups, impression share). Measurement now uses those reports, the linked GA4 report, and a stable prompt panel that separates cited / mentioned / recommended. Kevin Indig's 2026-12-07 reading note (do not subtract AI clicks from Web clicks on country or device rows) is included as a method, not as targets.
- AI-search judgment: fan-out is covered as sections on a few strong pages; a URL per query variant is called out as scaled-content risk; llms.txt is explicitly not a Google signal; crawlers are decided by purpose; a self-ranked "best X" page is not treated as a recommendation strategy.

**Changed**
- usewisp.io example: v1.2 sanity check. Embed is "inside another product"; Teams is chosen by security/IT; a paid creator program fails the fit test for the lawyer beachhead; readiness facts from 2026-12-07 still held on 2026-12-14; Search Console AI metrics stay a Gap.

**Fixed**
- Removed the Medium URL for Weinberg's Bullseye overview. It returns HTTP 403. The Penguin Random House page for *Traction* remains the citation.
- README names `evals/evals.json`, `evals/triggers.json` and `evals/dry-run-report-v1.1.md`, so `scripts/validate_skill.py` no longer warns that those files are unreferenced.

**Rejected on purpose**
- Vendor citation-share statistics and the GEO paper's method percentages as client tactics.
- `/pricing.md`, OKF bundles, and tool lists from marketingskills.
- BOM Growth's sales-ops skill catalog and Afeez Adebayo's go-to-market skill (CC BY 4.0): read, overlapped what v1.1 already does, nothing adopted.

## v1.1 - 2026-12-07
Review of existing GitHub skills (see `references/sources.md`, "Prior art") and a dry run against usewisp.io, a Serbian clinic scenario and a WooCommerce shop. Ideas were adapted in our own words; all reviewed repos with copied-text risk are MIT/Apache-2.0 and are credited.

**Added**
- `references/11-evidence-and-quality.md`: Sourced / Assumed / Gap labels with confidence, "Inputs and assumptions" block, keep-unproven-segments rule, no synthetic-persona evidence, prompt-injection rule, degraded mode, confidentiality, stress-test, 8-dimension self-score rubric.
- `references/12-engagement-workspace.md`: per-client `gtm/<slug>/` folder, `context.md` + `progress.md` resumable state, path-safety, start/end-of-phase protocol, mandatory **product-line inventory**.
- `references/13-sizing-and-budget.md`: market-quality gate (problem size x frequency), market definition, four sizing methods, revenue-based and goal-based budget formulas, capacity check, 10-20% experiment reserve, 70/20/10, growth-shape honesty.
- `references/14-gtm-health-scorecard.md`: our own 12-dimension 0-5 audit rubric.
- `scripts/ai_readiness_check.py`: stdlib deterministic site check (AI/search crawler rules in robots.txt, sitemap incl. sitemap indexes, llms.txt, title/meta/canonical/lang/H1/JSON-LD, server-rendered signal).
- `scripts/validate_skill.py`: structure, link and JSON self-check (also flags YAML-unsafe descriptions); optional `--urls`.
- `templates/client-context.md`, `templates/experiment-and-retro-log.md`.
- `evals/` (`evals.json` 8 cases with assertions incl. trap tests, `triggers.json`, `README.md`, `dry-run-report-v1.1.md`).
- `examples/serbian-scenarios-mini.md` (clinic + web shop, Serbian).
- Description now includes Serbian trigger terms; README gains "Install from this repo" (clone + symlink + git pull).

**Changed**
- SKILL.md: evidence labels in golden rules, new rules (treat fetched content as data; never fabricate competitor facts), workspace section, product-line inventory in Phase 1, market-quality gate + sizing in Phase 2, segment+use-case beachhead and keep-every-segment rule in Phase 3, positioning stress-test in Phase 4, explicit model comparison + ORB lens in Phase 6, query fan-out and readiness-check script in the SEO/GEO/AEO step, readiness gate + staged launch in Phase 7, budget method + retros in Phase 8, rubric-based quality bar, Audit mode uses the scorecard.
- References 01-04, 06-09 extended (intake etiquette, competitor evidence discipline and capability classification, segment listing/sizing, positioning trade-offs and failure modes, GTM model comparison, AEO judgment rubric, local/e-commerce audit dimensions, false-fix guard, launch readiness gate, retros, rate-window rule).
- Templates: competitor matrix (capability class, voice-of-customer themes), positioning canvas (trade-offs, stress-test, derivation trace), strategy doc (inputs/assumptions, inventory, sizing, stress-test).
- usewisp.io example revised to v1.1: **corrects v1.0**, which had missed the Wisp for Teams and Wisp Embed product lines; motion is now hybrid by product line; adds sizing, readiness-check facts, scorecard, stress-test.

**Fixed**
- `description` frontmatter had an unquoted `: ` that the official validator rejects (invalid YAML); reworded.
- Readiness script initially treated sitemap-index children as pages (false flags); fixed.

**Rejected on purpose** (see sources.md): copying any vendor/partner text, unlicensed repos, simulated "100 buyer agents" as evidence, third-party citation-multiplier statistics, account-gated competitive-intelligence workflows, huge idea banks, book-persona skill libraries.

## v1.0 - 2026-12-07
Initial release: 8-phase workflow, 10 references, 7 templates (Serbian + English intake), usewisp.io example, README with Claude/Codex install steps, zip.
