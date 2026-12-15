# mswim-related-work

Use when positioning an MSWiM paper: placing the model or protocol against prior analytical, simulation and measurement work, and the rule that papers must be unpublished and not under review elsewhere. Does not choose citations.

Venue: **MSWiM** (Wireless and mobile systems).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/mswim-related-work/` | `~/.claude/skills/mswim-related-work/` |
| Codex | `.agents/skills/mswim-related-work/` | `~/.agents/skills/mswim-related-work/` |
| Antigravity | `.agents/skills/mswim-related-work/` | `~/.gemini/config/skills/mswim-related-work/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/mswim/skills/mswim-related-work ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/mswim/skills/mswim-related-work ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/mswim/skills/mswim-related-work ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://easychair.org/cfp/MSWIM-2026 and to follow that page when they disagree.
