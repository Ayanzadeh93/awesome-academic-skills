# mswim-experiments

Use when designing and reporting MSWiM evaluations: the call stresses rigorous performance evaluation, simulation and measurement tools and testbeds but sets no protocol. Lists what to report for models, simulations and measurements. Does not run experiments.

Venue: **MSWiM** (Wireless and mobile systems).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/mswim-experiments/` | `~/.claude/skills/mswim-experiments/` |
| Codex | `.agents/skills/mswim-experiments/` | `~/.agents/skills/mswim-experiments/` |
| Antigravity | `.agents/skills/mswim-experiments/` | `~/.gemini/config/skills/mswim-experiments/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/mswim/skills/mswim-experiments ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/mswim/skills/mswim-experiments ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/mswim/skills/mswim-experiments ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://easychair.org/cfp/MSWIM-2026 and to follow that page when they disagree.
