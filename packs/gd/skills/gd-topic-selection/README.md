# gd-topic-selection

Use when deciding whether a result fits GD, the International Symposium on Graph Drawing and Network Visualization, which of the two tracks to choose and whether it is a long paper, short paper, poster or contest entry. Based on the 2026 call. Does not judge the result.

Venue: **GD** (Graph drawing and network visualization).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/gd-topic-selection/` | `~/.claude/skills/gd-topic-selection/` |
| Codex | `.agents/skills/gd-topic-selection/` | `~/.agents/skills/gd-topic-selection/` |
| Antigravity | `.agents/skills/gd-topic-selection/` | `~/.gemini/config/skills/gd-topic-selection/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/gd/skills/gd-topic-selection ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/gd/skills/gd-topic-selection ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/gd/skills/gd-topic-selection ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://graphdrawing.github.io/gd2026/pages/cfp and to follow that page when they disagree.
