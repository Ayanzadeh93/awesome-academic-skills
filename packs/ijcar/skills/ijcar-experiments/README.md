# ijcar-experiments

Use when presenting IJCAR evidence: the page solicits evaluations of working systems and states no evaluation rule, so this lists what to report for proofs, calculi and system benchmarks. Lists what to report. Does not run experiments.

Venue: **IJCAR** (Automated reasoning).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/ijcar-experiments/` | `~/.claude/skills/ijcar-experiments/` |
| Codex | `.agents/skills/ijcar-experiments/` | `~/.agents/skills/ijcar-experiments/` |
| Antigravity | `.agents/skills/ijcar-experiments/` | `~/.gemini/config/skills/ijcar-experiments/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/ijcar/skills/ijcar-experiments ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/ijcar/skills/ijcar-experiments ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/ijcar/skills/ijcar-experiments ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://tableaux-conf.github.io/web/ijcar-2026 and to follow that page when they disagree.
