# alenex-poster

Use when asked about a poster at ALENEX: the 2026 call describes no poster track or poster format. Says what is and is not stated and points to the program for any poster session. Does not invent a poster process.

Venue: **ALENEX** (Algorithm engineering).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/alenex-poster/` | `~/.claude/skills/alenex-poster/` |
| Codex | `.agents/skills/alenex-poster/` | `~/.agents/skills/alenex-poster/` |
| Antigravity | `.agents/skills/alenex-poster/` | `~/.gemini/config/skills/alenex-poster/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/alenex/skills/alenex-poster ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/alenex/skills/alenex-poster ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/alenex/skills/alenex-poster ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://easychair.org/cfp/ALENEX26 and to follow that page when they disagree.
