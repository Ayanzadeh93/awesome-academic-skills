# issre-related-work

Use when positioning an ISSRE paper: placing a RES contribution within the state of the art, relating a replication to the original, and the rule that submissions are original and unpublished. The call states no overlap policy beyond that. Does not choose citations.

Venue: **ISSRE** (Software reliability engineering).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/issre-related-work/` | `~/.claude/skills/issre-related-work/` |
| Codex | `.agents/skills/issre-related-work/` | `~/.agents/skills/issre-related-work/` |
| Antigravity | `.agents/skills/issre-related-work/` | `~/.gemini/config/skills/issre-related-work/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/issre/skills/issre-related-work ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/issre/skills/issre-related-work ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/issre/skills/issre-related-work ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://easychair.org/cfp/ISSRE2026 and to follow that page when they disagree.
