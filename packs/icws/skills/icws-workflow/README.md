# icws-workflow

Use when planning an ICWS submission against the 2026 schedule: one paper deadline with an extension, notification, camera-ready and registration, plus the separate registration rules and paper designators. Plans backwards from the dates. Does not write the paper.

Venue: **ICWS** (Web and service computing).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/icws-workflow/` | `~/.claude/skills/icws-workflow/` |
| Codex | `.agents/skills/icws-workflow/` | `~/.agents/skills/icws-workflow/` |
| Antigravity | `.agents/skills/icws-workflow/` | `~/.gemini/config/skills/icws-workflow/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/icws/skills/icws-workflow ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/icws/skills/icws-workflow ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/icws/skills/icws-workflow ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://services.conferences.computer.org/2026/icws/icws-call-for-papers/ and to follow that page when they disagree.
