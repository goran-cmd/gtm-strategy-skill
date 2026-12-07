# gtm-strategy-skill

A portable Agent Skill (open Agent Skills standard, https://agentskills.io/specification) for building client-ready go-to-market strategies: intake -> market & competitor research -> ICP & JTBD -> positioning & messaging -> pricing & packaging -> channel strategy (incl. SEO/GEO/AEO) -> 90-day launch plan -> metrics & iteration. Built for Sygnific (sygnific.rs). Works in Claude (Claude Code and claude.ai) and OpenAI Codex.

Client deliverables are written in the client's language (Serbian Latin by default for Serbian clients); the skill itself is in English because agents follow English instructions most reliably.

## Contents
```
gtm-strategy-skill/
├── SKILL.md                 # core workflow (loaded when the skill triggers)
├── README.md                # this file
├── references/              # detailed frameworks, loaded on demand
├── templates/               # intake (SR/EN), strategy doc, positioning canvas, competitor matrix, 90-day plan, metrics dashboard (MD + CSV)
└── examples/
    └── usewisp-gtm-strategy.md   # full worked example (Wisp, usewisp.io)
```

## Install from this repo

Clone once. This repository's root is the skill (`SKILL.md` is at the top of the clone), so symlink that clone into each agent's skills directory. Both tools then share one copy, and `git pull` updates them together.

### macOS / Linux
```bash
mkdir -p ~/skills ~/.claude/skills ~/.agents/skills
git clone git@github.com:goran-cmd/gtm-strategy-skill.git ~/skills/gtm-strategy-skill
ln -s ~/skills/gtm-strategy-skill ~/.claude/skills/gtm-strategy-skill   # Claude Code
ln -s ~/skills/gtm-strategy-skill ~/.agents/skills/gtm-strategy-skill   # Codex
```

Update anytime:
```bash
git -C ~/skills/gtm-strategy-skill pull
```

Optional daily pull at 09:15 (cron, or launchd on macOS):
```bash
# cron
(crontab -l 2>/dev/null; echo '15 9 * * * git -C "$HOME/skills/gtm-strategy-skill" pull --ff-only') | crontab -

# launchd
mkdir -p ~/Library/LaunchAgents && printf '%s\n' '<?xml version="1.0" encoding="UTF-8"?>' '<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">' '<plist version="1.0"><dict><key>Label</key><string>gtm-strategy-skill-pull</string><key>ProgramArguments</key><array><string>/usr/bin/git</string><string>-C</string><string>'"$HOME"'/skills/gtm-strategy-skill</string><string>pull</string><string>--ff-only</string></array><key>StartCalendarInterval</key><dict><key>Hour</key><integer>9</integer><key>Minute</key><integer>15</integer></dict></dict></plist>' > ~/Library/LaunchAgents/gtm-strategy-skill-pull.plist && launchctl bootstrap "gui/$(id -u)" ~/Library/LaunchAgents/gtm-strategy-skill-pull.plist
```

### Windows
From an elevated Command Prompt (`mklink /D` needs Administrator or Developer Mode):
```bat
mkdir "%USERPROFILE%\skills" "%USERPROFILE%\.claude\skills" "%USERPROFILE%\.agents\skills"
git clone git@github.com:goran-cmd/gtm-strategy-skill.git "%USERPROFILE%\skills\gtm-strategy-skill"
mklink /D "%USERPROFILE%\.claude\skills\gtm-strategy-skill" "%USERPROFILE%\skills\gtm-strategy-skill"
mklink /D "%USERPROFILE%\.agents\skills\gtm-strategy-skill" "%USERPROFILE%\skills\gtm-strategy-skill"
```

Update anytime:
```bat
git -C "%USERPROFILE%\skills\gtm-strategy-skill" pull
```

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

## Tips
- Connect SEO data tools (Ahrefs, DataForSEO, Search Console) and web search for best results; the skill degrades gracefully without them.
- Modes: full engagement (default), rapid, audit, single module - see SKILL.md.
- Update `references/sources.md` and the example when frameworks or tools change. Version is in the SKILL.md `metadata`.
