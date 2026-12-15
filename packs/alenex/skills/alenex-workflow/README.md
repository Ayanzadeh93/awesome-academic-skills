# alenex-workflow

Use when planning an ALENEX submission backward from the call: one July deadline for abstract and paper, notification in late August, the artifact evaluation window for accepted papers and the October camera-ready date. Does not set this year's dates.

Venue: **ALENEX** (Algorithm engineering).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/alenex-workflow/` | `~/.claude/skills/alenex-workflow/` |
| Codex | `.agents/skills/alenex-workflow/` | `~/.agents/skills/alenex-workflow/` |
| Antigravity | `.agents/skills/alenex-workflow/` | `~/.gemini/config/skills/alenex-workflow/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/alenex/skills/alenex-workflow ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/alenex/skills/alenex-workflow ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/alenex/skills/alenex-workflow ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://easychair.org/cfp/ALENEX26 and to follow that page when they disagree.
