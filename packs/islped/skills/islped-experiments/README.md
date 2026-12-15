# islped-experiments

Use when planning or reporting ISLPED evaluations: silicon, post-layout and RTL power numbers, circuit simulations, architecture and system models, AI accelerator benchmarks, and the proof of implementation the design contest asks for. Does not run experiments.

Venue: **ISLPED** (Low power electronics and design).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/islped-experiments/` | `~/.claude/skills/islped-experiments/` |
| Codex | `.agents/skills/islped-experiments/` | `~/.agents/skills/islped-experiments/` |
| Antigravity | `.agents/skills/islped-experiments/` | `~/.gemini/config/skills/islped-experiments/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/islped/skills/islped-experiments ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/islped/skills/islped-experiments ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/islped/skills/islped-experiments ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://islped.org/2026/call-for-papers/ and to follow that page when they disagree.
