# sat-topic-selection

Use when deciding whether a result fits SAT and which of its three categories, long, short or tool paper, to choose, including the out-of-scope rule for papers claiming to settle a major open question. Based on the 2026 call. Does not judge whether the idea is good.

Venue: **SAT** (Satisfiability).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/sat-topic-selection/` | `~/.claude/skills/sat-topic-selection/` |
| Codex | `.agents/skills/sat-topic-selection/` | `~/.agents/skills/sat-topic-selection/` |
| Antigravity | `.agents/skills/sat-topic-selection/` | `~/.gemini/config/skills/sat-topic-selection/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/sat/skills/sat-topic-selection ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/sat/skills/sat-topic-selection ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/sat/skills/sat-topic-selection ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://satisfiability.org/SAT26/pages/cfp and to follow that page when they disagree.
