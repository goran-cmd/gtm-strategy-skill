# 09 - Metrics & iteration

## Policy on numbers
- Baselines come from the client's own data. Industry benchmarks are only used when sourced (URL + date) and labelled as context, never as targets by default.
- Targets without a baseline are **provisional** and are reset after the first 30 days.

## North Star + input metrics
Pick one North Star that reflects delivered customer value and predicts revenue, plus 3-5 input metrics the team can move.

| Archetype | North Star examples | Input metrics |
|---|---|---|
| PLG SaaS / AI app | Weekly active users doing the core job (e.g., weekly active private sessions) | Signups, activation rate (aha within N days), free->paid conversion, week-4 retention, referral/invite rate |
| Sales-led B2B | Qualified pipeline created / ARR won | Target accounts engaged, meetings booked, win rate, sales cycle, ACV |
| E-commerce | Contribution margin after ad spend | Sessions by channel, conversion rate, AOV, repeat purchase rate, MER/ROAS, CAC vs first-order margin |
| Clinic | Booked first appointments (or treatments started) per week | GBP views/calls/direction requests, website booking conversion, review count & rating, no-show rate, patient LTV, referral share |

## Funnel / bowtie
Use Winning by Design's bowtie thinking (https://winningbydesign.com/): acquisition is only the left side; onboarding/activation, retention, expansion and referral on the right side compound growth. Report both sides.

## Dashboard
Use `templates/metrics-dashboard.md` / `.csv`. Columns: metric, definition, source, owner, baseline, 30/60/90-day target, frequency, current, status.

## AI-search metrics
Stable prompt panel: cited / mentioned / recommended, with sample size. Search Console Generative AI clicks, impressions, CTR and (where the Insights card exists) query-group impression share. GA4 Generative AI report for Google, plus a separate channel group for chatgpt.com, perplexity.ai, claude.ai and the other assistants. Branded search and "how did you hear about us?". Do not add AI clicks on top of Web clicks. Details and the subtraction caveat: `07-seo-geo-aeo.md`.

## Cadence
- **Weekly (15-30 min)**: KPI check, experiment status, blockers.
- **Monthly**: experiment review (keep/kill/scale), channel budget reallocation, AEO re-measurement.
- **Quarterly**: strategy review - ICP still right? positioning still winning? channels saturating? pricing?

## Experiment log
| ID | Hypothesis (If we..., then..., because...) | Metric | Expected effect | Start | End | Result | Decision |
|---|---|---|---|---|---|---|---|

## PMF signals (early-stage)
- Sean Ellis test: share of active users who would be "very disappointed" without the product (pmfsurvey.com; Superhuman's PMF engine write-up: https://review.firstround.com/how-superhuman-built-an-engine-to-find-product-market-fit/)
- Flattening retention curves by cohort, organic/word-of-mouth share rising.

## Retros and learnings
Use `templates/experiment-and-retro-log.md`. Compare goal vs actual with sources; separate observation from interpretation; end every retro with repeat / change / stop and owners. Append durable lessons to the **Learnings log** in `context.md` so the next engagement phase and future clients (with permission, anonymised) benefit.

## When rates are computed
Divide only by cohorts whose observation window has closed (a trial still inside its window is *pending*, not failed). State the window next to every rate.
