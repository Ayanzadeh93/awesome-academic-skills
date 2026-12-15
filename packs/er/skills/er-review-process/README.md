# er-review-process

Use when anticipating ER reviews: double-blind review by at least three program committee members, a meta-review by a program board member, the extra criteria for short papers and the desk-rejection triggers. The call describes no rebuttal. Does not predict scores.

Venue: **ER** (Conceptual modeling).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/er-review-process/` | `~/.claude/skills/er-review-process/` |
| Codex | `.agents/skills/er-review-process/` | `~/.agents/skills/er-review-process/` |
| Antigravity | `.agents/skills/er-review-process/` | `~/.gemini/config/skills/er-review-process/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/er/skills/er-review-process ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/er/skills/er-review-process ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/er/skills/er-review-process ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://er2026.org/cfp.html and to follow that page when they disagree.
