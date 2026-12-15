# er-experiments

Use when planning or reporting the evaluation in an ER paper: case studies, empirical and qualitative studies, comparative and benchmarking studies, tool runs and formal properties, matched to full or short paper expectations. Does not run studies.

Venue: **ER** (Conceptual modeling).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/er-experiments/` | `~/.claude/skills/er-experiments/` |
| Codex | `.agents/skills/er-experiments/` | `~/.agents/skills/er-experiments/` |
| Antigravity | `.agents/skills/er-experiments/` | `~/.gemini/config/skills/er-experiments/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/er/skills/er-experiments ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/er/skills/er-experiments ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/er/skills/er-experiments ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://er2026.org/cfp.html and to follow that page when they disagree.
