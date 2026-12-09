# ecai-experiments

Use when planning experiments or analysis for an ECAI paper whose evidence must fit 7 pages: choosing baselines, budgets, repeated runs, tests, and showing failure cases for a broad AI audience. Does not run anything.

Venue: **ECAI** (Artificial intelligence).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/ecai-experiments/` | `~/.claude/skills/ecai-experiments/` |
| Codex | `.agents/skills/ecai-experiments/` | `~/.agents/skills/ecai-experiments/` |
| Antigravity | `.agents/skills/ecai-experiments/` | `~/.gemini/config/skills/ecai-experiments/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/ecai/skills/ecai-experiments ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/ecai/skills/ecai-experiments ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/ecai/skills/ecai-experiments ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://ecai2027.org/calls/main-track.html and to follow that page when they disagree.
