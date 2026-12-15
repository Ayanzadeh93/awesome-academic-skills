# caise-topic-selection

Use when deciding whether a result fits CAiSE 2027 and which of its three paper types, technical, empirical or exploratory, to choose, with the Hybrid Intelligent Information Systems Engineering theme and the call's demand to position the work in the wider IS Engineering context. Does not judge whether the idea is good.

Venue: **CAiSE** (Information systems engineering).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/caise-topic-selection/` | `~/.claude/skills/caise-topic-selection/` |
| Codex | `.agents/skills/caise-topic-selection/` | `~/.agents/skills/caise-topic-selection/` |
| Antigravity | `.agents/skills/caise-topic-selection/` | `~/.gemini/config/skills/caise-topic-selection/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/caise/skills/caise-topic-selection ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/caise/skills/caise-topic-selection ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/caise/skills/caise-topic-selection ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://caise2027seville.org/calls/papers/ and to follow that page when they disagree.
