# issre-artifact

Use when preparing ISSRE artifact evaluation: an AE track open to accepted papers that awards badges shown in the proceedings, with AE chairs named in the call and no dates, formats or badge definitions in the text read. Says what is and is not stated. Does not package code.

Venue: **ISSRE** (Software reliability engineering).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/issre-artifact/` | `~/.claude/skills/issre-artifact/` |
| Codex | `.agents/skills/issre-artifact/` | `~/.agents/skills/issre-artifact/` |
| Antigravity | `.agents/skills/issre-artifact/` | `~/.gemini/config/skills/issre-artifact/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/issre/skills/issre-artifact ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/issre/skills/issre-artifact ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/issre/skills/issre-artifact ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://easychair.org/cfp/ISSRE2026 and to follow that page when they disagree.
