# issre-submission

Use when auditing the final ISSRE PDF: category page limits including references, the EasyChair upload, one date for abstract and paper, and the fact that the template and anonymity rule were not readable. Reports blockers. Does not edit.

Venue: **ISSRE** (Software reliability engineering).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/issre-submission/` | `~/.claude/skills/issre-submission/` |
| Codex | `.agents/skills/issre-submission/` | `~/.agents/skills/issre-submission/` |
| Antigravity | `.agents/skills/issre-submission/` | `~/.gemini/config/skills/issre-submission/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/issre/skills/issre-submission ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/issre/skills/issre-submission ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/issre/skills/issre-submission ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://easychair.org/cfp/ISSRE2026 and to follow that page when they disagree.
