# alenex-artifact

Use when preparing ALENEX artifact evaluation: voluntary evaluation for accepted papers, a September submission and October notification in 2025, a separate committee, SIAM availability and reproducibility badges, and the effect on journal invitations. Does not package code.

Venue: **ALENEX** (Algorithm engineering).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/alenex-artifact/` | `~/.claude/skills/alenex-artifact/` |
| Codex | `.agents/skills/alenex-artifact/` | `~/.agents/skills/alenex-artifact/` |
| Antigravity | `.agents/skills/alenex-artifact/` | `~/.gemini/config/skills/alenex-artifact/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/alenex/skills/alenex-artifact ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/alenex/skills/alenex-artifact ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/alenex/skills/alenex-artifact ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://easychair.org/cfp/ALENEX26 and to follow that page when they disagree.
