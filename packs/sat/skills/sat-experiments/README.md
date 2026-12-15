# sat-experiments

Use when designing or auditing the experimental evaluation of a SAT paper: instance sets, solver versions, time and memory limits, PAR scores and cactus plots, answer validation and honest reporting of unsolved instances. Does not run experiments.

Venue: **SAT** (Satisfiability).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/sat-experiments/` | `~/.claude/skills/sat-experiments/` |
| Codex | `.agents/skills/sat-experiments/` | `~/.agents/skills/sat-experiments/` |
| Antigravity | `.agents/skills/sat-experiments/` | `~/.gemini/config/skills/sat-experiments/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/sat/skills/sat-experiments ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/sat/skills/sat-experiments ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/sat/skills/sat-experiments ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://satisfiability.org/SAT26/pages/cfp and to follow that page when they disagree.
