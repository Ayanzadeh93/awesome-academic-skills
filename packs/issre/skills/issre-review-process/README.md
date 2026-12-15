# issre-review-process

Use when anticipating ISSRE reviews: criteria appropriate to each category, a rebuttal period, early notification and an author revision period before final notification, and the absence of a stated review model or score scale in the call text. Does not predict scores.

Venue: **ISSRE** (Software reliability engineering).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/issre-review-process/` | `~/.claude/skills/issre-review-process/` |
| Codex | `.agents/skills/issre-review-process/` | `~/.agents/skills/issre-review-process/` |
| Antigravity | `.agents/skills/issre-review-process/` | `~/.gemini/config/skills/issre-review-process/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/issre/skills/issre-review-process ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/issre/skills/issre-review-process ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/issre/skills/issre-review-process ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://easychair.org/cfp/ISSRE2026 and to follow that page when they disagree.
