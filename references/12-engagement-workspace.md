# 12 - Engagement workspace, shared context & resumability

Pattern adapted from coreyhaines31/marketingskills (shared product-marketing context + resumable plan state), emotixco/claude-skills-founder (saved facts + "ask once") and mia-ppp/PMM-Skills (single source of truth with approval) - see `sources.md`.

## Folder per client
Create (or reuse) `gtm/<client-slug>/` in the current project. `<client-slug>` = lowercase `[a-z0-9-]` only; reject `..`, `/`, absolute paths; never read or write outside `gtm/`.

```
gtm/<client-slug>/
├── context.md          # shared facts + approved positioning ("source of truth"), versioned
├── progress.md         # phase checklist, decisions taken, open questions, next step
├── 01-discovery.md  02-market.md  03-icp-jtbd.md  04-positioning.md
├── 05-pricing.md  06-channels.md  07-90-day-plan.md  08-metrics.md
├── gtm-strategy.<lang>.md   # final client-facing document (client's language)
└── evidence/            # raw pulls (keyword exports, prompt-panel runs, screenshots notes, readiness-check JSON)
```

## Start-of-run protocol
1. Read `context.md` and `progress.md` if they exist; summarise state in 3 lines and resume at the first unfinished phase. Do not re-ask what is already saved.
2. If the folder does not exist, create it from `templates/client-context.md`; try to auto-draft from the public website first, then ask only what is missing (one batch, not one question at a time unless interviewing live).
3. Never silently overwrite a finalised deliverable: offer revise as v{N+1}, start fresh, or reopen one section.

## End-of-phase protocol
1. Save the phase artifact; first line `<!-- phase NN · YYYY-MM-DD · input: <one line> -->`.
2. Update `progress.md` (done / decisions / open questions / next step) and append new client-stated facts to `context.md` (only facts given by the client or sourced; never estimates).
3. Show the user a 5-line summary + decisions needed. Strategy-changing edits to `context.md` (positioning, ICP, pricing) need the user's/client's approval - propose, don't silently rewrite.

## context.md essentials (see `templates/client-context.md`)
Product line inventory (every product/offer + its motion), category, ICP/beachhead, JTBD, true alternatives, positioning one-liner, proof points, customer language (verbatim phrases), brand voice, constraints, goals, **learnings log**, **document version + changelog**.

Push for **verbatim customer language** (reviews, interviews, support tickets): exact phrases beat polished descriptions and feed messaging and AEO prompts.

## Product-line inventory (mandatory in Phase 1-2)
Before researching, enumerate EVERY product, offer and audience the client sells, from: sitemap.xml, main nav + footer, pricing page, docs subdomains, app stores, GitHub/organisation pages, LinkedIn company page. One row each: name, audience, motion (self-serve / sales-led / partner), price signal, URL. Many businesses have more than the homepage hero suggests - a strategy built on one line is wrong for the others.
