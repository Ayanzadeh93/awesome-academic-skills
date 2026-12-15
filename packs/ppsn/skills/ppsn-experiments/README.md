# ppsn-experiments

Use when designing or auditing the empirical study of a PPSN paper: benchmark suites, budgets, repeated runs with seeds, statistical tests, parameter tuning fairness, performance profiles and anytime behaviour. Does not run experiments.

Venue: **PPSN** (Evolutionary computation).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/ppsn-experiments/` | `~/.claude/skills/ppsn-experiments/` |
| Codex | `.agents/skills/ppsn-experiments/` | `~/.agents/skills/ppsn-experiments/` |
| Antigravity | `.agents/skills/ppsn-experiments/` | `~/.gemini/config/skills/ppsn-experiments/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/ppsn/skills/ppsn-experiments ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/ppsn/skills/ppsn-experiments ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/ppsn/skills/ppsn-experiments ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://ppsn2026.disi.unitn.it/ and to follow that page when they disagree.
