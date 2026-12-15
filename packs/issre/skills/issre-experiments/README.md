# issre-experiments

Use when designing and reporting ISSRE evaluations: validation and its limits for RES, realistic case studies for tools, baseline results and a reproducibility package for benchmarks, and dataset statistics for dataset papers. Lists what to report. Does not run experiments.

Venue: **ISSRE** (Software reliability engineering).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/issre-experiments/` | `~/.claude/skills/issre-experiments/` |
| Codex | `.agents/skills/issre-experiments/` | `~/.agents/skills/issre-experiments/` |
| Antigravity | `.agents/skills/issre-experiments/` | `~/.gemini/config/skills/issre-experiments/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/issre/skills/issre-experiments ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/issre/skills/issre-experiments ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/issre/skills/issre-experiments ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://easychair.org/cfp/ISSRE2026 and to follow that page when they disagree.
