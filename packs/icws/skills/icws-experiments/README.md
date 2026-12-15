# icws-experiments

Use when designing or reporting ICWS evaluations: QoS measurement, service datasets and benchmarks, LLM and agent service benchmarks, case studies and the dataset-and-benchmark theme. The call sets no experimental standard. Does not run experiments.

Venue: **ICWS** (Web and service computing).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/icws-experiments/` | `~/.claude/skills/icws-experiments/` |
| Codex | `.agents/skills/icws-experiments/` | `~/.agents/skills/icws-experiments/` |
| Antigravity | `.agents/skills/icws-experiments/` | `~/.gemini/config/skills/icws-experiments/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/icws/skills/icws-experiments ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/icws/skills/icws-experiments ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/icws/skills/icws-experiments ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://services.conferences.computer.org/2026/icws/icws-call-for-papers/ and to follow that page when they disagree.
