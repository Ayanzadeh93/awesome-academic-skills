# icst-experiments

Use when planning or auditing the evaluation of an ICST paper: subjects, baselines, budgets, repeated runs for randomised techniques, statistical tests, fault and bug evidence, and threats to validity. Does not run anything.

Venue: **ICST** (Software testing, verification and validation).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/icst-experiments/` | `~/.claude/skills/icst-experiments/` |
| Codex | `.agents/skills/icst-experiments/` | `~/.agents/skills/icst-experiments/` |
| Antigravity | `.agents/skills/icst-experiments/` | `~/.gemini/config/skills/icst-experiments/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/icst/skills/icst-experiments ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/icst/skills/icst-experiments ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/icst/skills/icst-experiments ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://conf.researchr.org/track/icst-2027/icst-2027-research-papers and to follow that page when they disagree.
