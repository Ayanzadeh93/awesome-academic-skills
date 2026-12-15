# ppsn-topic-selection

Use when deciding whether a result fits PPSN and how to frame it, from rigorous mathematical results to empirical studies on iterative optimization heuristics and their links to machine learning. Based on the 2026 pages. Does not judge whether the idea is good.

Venue: **PPSN** (Evolutionary computation).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/ppsn-topic-selection/` | `~/.claude/skills/ppsn-topic-selection/` |
| Codex | `.agents/skills/ppsn-topic-selection/` | `~/.agents/skills/ppsn-topic-selection/` |
| Antigravity | `.agents/skills/ppsn-topic-selection/` | `~/.gemini/config/skills/ppsn-topic-selection/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/ppsn/skills/ppsn-topic-selection ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/ppsn/skills/ppsn-topic-selection ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/ppsn/skills/ppsn-topic-selection ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://ppsn2026.disi.unitn.it/ and to follow that page when they disagree.
