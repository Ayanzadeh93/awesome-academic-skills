# mswim-topic-selection

Use when deciding whether work fits MSWiM: modeling, analysis and simulation of wireless and mobile systems with an emphasis on rigorous performance evaluation, the call's topic list, and full versus short papers. Reports fit. Does not rank ideas.

Venue: **MSWiM** (Wireless and mobile systems).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/mswim-topic-selection/` | `~/.claude/skills/mswim-topic-selection/` |
| Codex | `.agents/skills/mswim-topic-selection/` | `~/.agents/skills/mswim-topic-selection/` |
| Antigravity | `.agents/skills/mswim-topic-selection/` | `~/.gemini/config/skills/mswim-topic-selection/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/mswim/skills/mswim-topic-selection ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/mswim/skills/mswim-topic-selection ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/mswim/skills/mswim-topic-selection ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://easychair.org/cfp/MSWIM-2026 and to follow that page when they disagree.
