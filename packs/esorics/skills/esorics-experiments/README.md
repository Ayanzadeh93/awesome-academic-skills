# esorics-experiments

Use when designing the security evidence for an ESORICS paper: the call states no evaluation rules, so this lists what to report, namely threat model, attack or proof setup, baselines, cost and limits. Lists what to report. Does not run experiments.

Venue: **ESORICS** (Computer security and privacy).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/esorics-experiments/` | `~/.claude/skills/esorics-experiments/` |
| Codex | `.agents/skills/esorics-experiments/` | `~/.agents/skills/esorics-experiments/` |
| Antigravity | `.agents/skills/esorics-experiments/` | `~/.gemini/config/skills/esorics-experiments/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/esorics/skills/esorics-experiments ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/esorics/skills/esorics-experiments ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/esorics/skills/esorics-experiments ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://easychair.org/cfp/ESORICS-2026 and to follow that page when they disagree.
