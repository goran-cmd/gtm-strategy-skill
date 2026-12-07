# gtm-strategy-skill

A portable Agent Skill (open Agent Skills standard, https://agentskills.io/specification) for building client-ready go-to-market strategies: intake -> market & competitor research -> ICP & JTBD -> positioning & messaging -> pricing & packaging -> channel strategy (incl. SEO/GEO/AEO) -> 90-day launch plan -> metrics & iteration. Built for Sygnific (sygnific.rs). Works in Claude (Claude Code and claude.ai) and OpenAI Codex.

Client deliverables are written in the client's language (Serbian Latin by default for Serbian clients); the skill itself is in English because agents follow English instructions most reliably.

## Contents
```
gtm-strategy-skill/
├── SKILL.md                 # core workflow (loaded when the skill triggers)
├── README.md                # this file
├── CHANGELOG.md
├── references/              # 14 detailed frameworks + sources, loaded on demand
├── templates/               # intake (SR/EN), client context, strategy doc, positioning canvas, competitor matrix, 90-day plan, metrics dashboard (MD + CSV), experiment & retro log
├── scripts/                 # ai_readiness_check.py (site/AI-crawler facts), validate_skill.py (self-check)
├── evals/                   # test cases with assertions, trigger tests, dry-run report
└── examples/
    ├── usewisp-gtm-strategy.md       # full worked example (Wisp, usewisp.io)
    └── serbian-scenarios-mini.md     # clinic + web shop, condensed, Serbian
```
Python 3 (standard library only) is needed only for the two optional scripts.

## Install - Claude Code
Docs: https://code.claude.com/docs/en/skills
```bash
# personal (all projects on this machine)
mkdir -p ~/.claude/skills
cp -R gtm-strategy-skill ~/.claude/skills/
# or project-only (commit to the repo to share with a team)
mkdir -p .claude/skills && cp -R gtm-strategy-skill .claude/skills/
```
Start `claude`, then either ask naturally ("Napravi GTM strategiju za klijenta X") or run `/gtm-strategy-skill`.

## Install - claude.ai (web/desktop app)
Docs: https://support.claude.com/en/articles/12512180-use-skills-in-claude
1. Make sure code execution / file creation is enabled in Settings -> Capabilities.
2. Customize -> Skills -> "+" -> Upload a skill -> choose `gtm-strategy-skill.zip` (the ZIP's top-level folder is `gtm-strategy-skill/` with `SKILL.md` inside, matching the `name` field).
3. Toggle the skill on and ask for a GTM strategy.

## Install - OpenAI Codex (CLI, IDE extension, app)
Docs: https://learn.chatgpt.com/docs/build-skills.md
```bash
# personal (all repositories) - current standard location
mkdir -p ~/.agents/skills
cp -R gtm-strategy-skill ~/.agents/skills/
# or repository-scoped
mkdir -p .agents/skills && cp -R gtm-strategy-skill .agents/skills/
```
`~/.codex/skills/` still works as a legacy location. Restart Codex if the skill doesn't appear. Use it with `$gtm-strategy-skill` (or `/skills`), or just describe the task - Codex picks skills by their description.

### Optional: AGENTS.md hint for Codex (or any AGENTS.md-aware agent)
If you keep client work in a dedicated repo/folder, add this to its `AGENTS.md` (https://agents.md/) so the agent always uses the skill:
```markdown
## GTM work
For any go-to-market, positioning, ICP, pricing, channel, launch or AEO/GEO task, use the `gtm-strategy-skill` skill
(~/.agents/skills/gtm-strategy-skill/SKILL.md). Write client deliverables in the client's language
(Serbian Latin by default). Cite sources with URLs and dates; never invent numbers.
```

## Install both at once (one copy, symlinks)
```bash
mkdir -p ~/skills ~/.claude/skills ~/.agents/skills
cp -R gtm-strategy-skill ~/skills/
ln -s ~/skills/gtm-strategy-skill ~/.claude/skills/gtm-strategy-skill
ln -s ~/skills/gtm-strategy-skill ~/.agents/skills/gtm-strategy-skill
```
Both Claude Code and Codex follow symlinked skill folders, so you edit one copy.

## Install from this repo (git clone + symlink; update with git pull)
Repo: https://github.com/goran-cmd/gtm-strategy-skill
```bash
git clone https://github.com/goran-cmd/gtm-strategy-skill.git ~/skills/gtm-strategy-skill
mkdir -p ~/.claude/skills ~/.agents/skills
ln -s ~/skills/gtm-strategy-skill ~/.claude/skills/gtm-strategy-skill    # Claude Code
ln -s ~/skills/gtm-strategy-skill ~/.agents/skills/gtm-strategy-skill    # Codex
# update later (both agents see the change immediately)
git -C ~/skills/gtm-strategy-skill pull
```
The folder name must stay `gtm-strategy-skill` (it must match the `name` in SKILL.md). Restart the agent if a new skill does not appear. For claude.ai build the zip from a clone: `cd ~/skills && python3 -c "import shutil;shutil.make_archive('gtm-strategy-skill','zip','.','gtm-strategy-skill')"` and upload it (remove `.git` first if upload size matters).

## Verify the install
```bash
python3 ~/skills/gtm-strategy-skill/scripts/validate_skill.py          # structure and links
python3 -m venv .venv && .venv/bin/pip install skills-ref && .venv/bin/agentskills validate ~/skills/gtm-strategy-skill   # official reference validator (venv avoids PEP 668 errors)
python3 ~/skills/gtm-strategy-skill/scripts/ai_readiness_check.py https://example.com --pages 3   # try the site check
```
Test prompts with pass/fail assertions are in `evals/`.

## Tips
- Connect SEO data tools (Ahrefs, DataForSEO, Search Console) and web search for best results; the skill degrades gracefully without them.
- Modes: full engagement (default), rapid, audit, single module - see SKILL.md.
- Client work lives in `gtm/<client-slug>/` (see `references/12-engagement-workspace.md`); keep it out of public repos.
- Update `references/sources.md`, `CHANGELOG.md` and the example when frameworks or tools change. Version is in the SKILL.md `metadata`.
