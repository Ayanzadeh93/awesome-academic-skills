# issre-workflow

Use when planning an ISSRE research submission backward from the 2026 call: one April deadline for abstract and paper, a short rebuttal in June, early notification and a revision period before final notification, then August camera-ready. Does not set this year's dates.

Venue: **ISSRE** (Software reliability engineering).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/issre-workflow/` | `~/.claude/skills/issre-workflow/` |
| Codex | `.agents/skills/issre-workflow/` | `~/.agents/skills/issre-workflow/` |
| Antigravity | `.agents/skills/issre-workflow/` | `~/.gemini/config/skills/issre-workflow/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/issre/skills/issre-workflow ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/issre/skills/issre-workflow ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/issre/skills/issre-workflow ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://easychair.org/cfp/ISSRE2026 and to follow that page when they disagree.
