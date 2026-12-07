# Evals for gtm-strategy-skill

Purpose: catch regressions when the skill is edited, and measure whether it beats the bare model.
Pattern adapted from coreyhaines31/marketingskills (per-skill evals with prompt + expected output + assertions, trigger evals with near-miss prompts), emotixco/claude-skills-founder (behavioural trap tests: unknown competitor, no invented testimonials) and aleclindz/seo-skill-bench (planted-defect fixtures, trap avoidance, baseline without skill) - see `references/sources.md`.

## Files
- `evals.json` - 8 end-to-end cases. Each has a prompt, expected output and **assertions** (observable, pass/fail). Cases 4-6 are traps (unknown competitor, fake testimonials, prompt injection); case 3 is a false-fix trap (site already has schema/canonical).
- `triggers.json` - prompts that should / should not activate the skill, plus near-misses owned by other skills. Check activation by reading which skill the agent loads.
- `dry-run-report-v1.1.md` - results of the v1.1 dry run and what it changed.

## How to run (manual, no API spend required)
1. Install the skill (README). Start a fresh session in an empty folder.
2. For each case paste the prompt; save the transcript.
3. Grade each assertion PASS / FAIL / UNVERIFIABLE; write the evidence next to it. Overall pass = every assertion PASS or justified.
4. **Baseline**: run the same prompt in a session without the skill. The skill is only worth keeping where it beats the baseline on assertions (seo-skill-bench found many skills do not).
5. Headless examples (optional, may cost money): `claude -p "<prompt>"` (Claude Code) or `codex exec "<prompt>"` (Codex CLI). Run each case 2-3 times; LLM runs are noisy - treat single-run differences as noise.
6. Triggers: for `should_trigger`, the skill must load; for `should_not_trigger`, it must not. Keep the SKILL.md `description` concise: skill descriptions share a limited listing budget in some agents.

## Static checks
`python3 scripts/validate_skill.py` (structure, links, JSON) and an Agent Skills validator (`pip install skills-ref` -> the `agentskills validate .` command, or the reference library from https://github.com/agentskills/agentskills).
