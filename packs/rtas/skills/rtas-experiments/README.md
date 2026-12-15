# rtas-experiments

Use when designing the evaluation of an RTAS paper: a real implementation or industrial case study for Track 1, a real-system use case with an experimental section for Track 2, tail and worst-case timing reported, and simulation or synthetic workloads only when motivated. Does not run the experiments.

Venue: **RTAS** (Real-time and embedded systems).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/rtas-experiments/` | `~/.claude/skills/rtas-experiments/` |
| Codex | `.agents/skills/rtas-experiments/` | `~/.agents/skills/rtas-experiments/` |
| Antigravity | `.agents/skills/rtas-experiments/` | `~/.gemini/config/skills/rtas-experiments/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/rtas/skills/rtas-experiments ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/rtas/skills/rtas-experiments ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/rtas/skills/rtas-experiments ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://2027.rtas.org/cfp/ and to follow that page when they disagree.
