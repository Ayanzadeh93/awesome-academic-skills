# ppsn-review-process

Use when you need to know how a PPSN paper is reviewed: single-blind review, the 2026 timeline for reviews and notification, and what the site does not say about criteria, reviewer numbers and rebuttal. Does not predict outcomes.

Venue: **PPSN** (Evolutionary computation).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/ppsn-review-process/` | `~/.claude/skills/ppsn-review-process/` |
| Codex | `.agents/skills/ppsn-review-process/` | `~/.agents/skills/ppsn-review-process/` |
| Antigravity | `.agents/skills/ppsn-review-process/` | `~/.gemini/config/skills/ppsn-review-process/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/ppsn/skills/ppsn-review-process ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/ppsn/skills/ppsn-review-process ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/ppsn/skills/ppsn-review-process ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://ppsn2026.disi.unitn.it/ and to follow that page when they disagree.
