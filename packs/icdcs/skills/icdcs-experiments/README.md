# icdcs-experiments

Use when designing and reporting ICDCS experiments: the call states no evaluation rules, only an encouraged anonymised repository with code, scripts and data. Lists what to report for a distributed-systems claim within eleven pages. Does not run experiments.

Venue: **ICDCS** (Distributed computing).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/icdcs-experiments/` | `~/.claude/skills/icdcs-experiments/` |
| Codex | `.agents/skills/icdcs-experiments/` | `~/.agents/skills/icdcs-experiments/` |
| Antigravity | `.agents/skills/icdcs-experiments/` | `~/.gemini/config/skills/icdcs-experiments/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/icdcs/skills/icdcs-experiments ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/icdcs/skills/icdcs-experiments ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/icdcs/skills/icdcs-experiments ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://icdcs2026.icdcs.org/calls/call-for-papers/ and to follow that page when they disagree.
