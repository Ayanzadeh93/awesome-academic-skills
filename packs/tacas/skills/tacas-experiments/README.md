# tacas-experiments

Use when designing or auditing the evaluation of a TACAS paper: benchmarks, baselines, resource limits, repeated runs, unknown and timeout results, and the tool-paper requirement to benchmark against other tools and earlier versions. Does not run experiments.

Venue: **TACAS** (Verification and analysis tools).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/tacas-experiments/` | `~/.claude/skills/tacas-experiments/` |
| Codex | `.agents/skills/tacas-experiments/` | `~/.agents/skills/tacas-experiments/` |
| Antigravity | `.agents/skills/tacas-experiments/` | `~/.gemini/config/skills/tacas-experiments/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/tacas/skills/tacas-experiments ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/tacas/skills/tacas-experiments ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/tacas/skills/tacas-experiments ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://etaps.org/2027/conferences/tacas/ and to follow that page when they disagree.
