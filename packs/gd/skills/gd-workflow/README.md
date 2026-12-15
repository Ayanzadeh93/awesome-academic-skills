# gd-workflow

Use when planning a GD submission cycle with the 2026 dates as a template: abstract 6 May, paper 13 May, notification 24 June, poster 8 July, camera-ready 29 July, contest 5 August. Builds a backward plan. Does not state next edition's dates.

Venue: **GD** (Graph drawing and network visualization).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/gd-workflow/` | `~/.claude/skills/gd-workflow/` |
| Codex | `.agents/skills/gd-workflow/` | `~/.agents/skills/gd-workflow/` |
| Antigravity | `.agents/skills/gd-workflow/` | `~/.gemini/config/skills/gd-workflow/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/gd/skills/gd-workflow ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/gd/skills/gd-workflow ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/gd/skills/gd-workflow ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://graphdrawing.github.io/gd2026/pages/cfp and to follow that page when they disagree.
