# gd-poster

Use when submitting or preparing a GD poster: an 80-line abstract plus the poster as two PDFs, single-blind, due 8 July in the 2026 cycle, late-breaking results that may appear elsewhere, and the Best Poster Award. The call gives no poster size. Does not state one.

Venue: **GD** (Graph drawing and network visualization).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/gd-poster/` | `~/.claude/skills/gd-poster/` |
| Codex | `.agents/skills/gd-poster/` | `~/.agents/skills/gd-poster/` |
| Antigravity | `.agents/skills/gd-poster/` | `~/.gemini/config/skills/gd-poster/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/gd/skills/gd-poster ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/gd/skills/gd-poster ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/gd/skills/gd-poster ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://graphdrawing.github.io/gd2026/pages/cfp and to follow that page when they disagree.
