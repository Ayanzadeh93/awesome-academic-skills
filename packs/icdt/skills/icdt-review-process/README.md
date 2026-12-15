# icdt-review-process

Use when anticipating ICDT reviews: anonymous review for regular papers with a program committee and senior members, desk rejection for scope, integrity or conflict violations, a rebuttal only in cycle 2, and best-paper and newcomer awards. Does not predict scores.

Venue: **ICDT** (Database theory).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/icdt-review-process/` | `~/.claude/skills/icdt-review-process/` |
| Codex | `.agents/skills/icdt-review-process/` | `~/.agents/skills/icdt-review-process/` |
| Antigravity | `.agents/skills/icdt-review-process/` | `~/.gemini/config/skills/icdt-review-process/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/icdt/skills/icdt-review-process ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/icdt/skills/icdt-review-process ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/icdt/skills/icdt-review-process ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://edbticdt2027.github.io/contents/ICDT_CFP.html and to follow that page when they disagree.
