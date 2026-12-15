# foga-topic-selection

Use when deciding whether work fits FOGA: the foundations of evolutionary algorithms and randomized search heuristics, from rigorous mathematical results to careful empirical studies, with the listed topics and the invitation to extend a recent short paper. Reports fit. Does not rank ideas.

Venue: **FOGA** (Evolutionary computation theory).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/foga-topic-selection/` | `~/.claude/skills/foga-topic-selection/` |
| Codex | `.agents/skills/foga-topic-selection/` | `~/.agents/skills/foga-topic-selection/` |
| Antigravity | `.agents/skills/foga-topic-selection/` | `~/.gemini/config/skills/foga-topic-selection/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/foga/skills/foga-topic-selection ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/foga/skills/foga-topic-selection ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/foga/skills/foga-topic-selection ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://naco.liacs.nl/foga2025/submission and to follow that page when they disagree.
