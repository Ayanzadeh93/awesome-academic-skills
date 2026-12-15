# itcs-workflow

Use when planning an ITCS submission cycle with the 2027 dates as a template: abstract 2 September 2026, paper 4 September, notification 6 November, conference 12-15 January 2027. Builds a backward plan. Does not state a camera-ready date, which the page does not give.

Venue: **ITCS** (Theoretical computer science).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/itcs-workflow/` | `~/.claude/skills/itcs-workflow/` |
| Codex | `.agents/skills/itcs-workflow/` | `~/.agents/skills/itcs-workflow/` |
| Antigravity | `.agents/skills/itcs-workflow/` | `~/.gemini/config/skills/itcs-workflow/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/itcs/skills/itcs-workflow ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/itcs/skills/itcs-workflow ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/itcs/skills/itcs-workflow ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://itcs-conf.org/ and to follow that page when they disagree.
