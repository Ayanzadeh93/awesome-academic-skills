# issre-writing-style

Use when drafting an ISSRE paper: argue novelty with concrete evidence, explain validation and its limits (RES), centre lessons learned (PER), or cover foundations, design and experiments (TAR). The call sets no style rules. Does not write the text.

Venue: **ISSRE** (Software reliability engineering).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/issre-writing-style/` | `~/.claude/skills/issre-writing-style/` |
| Codex | `.agents/skills/issre-writing-style/` | `~/.agents/skills/issre-writing-style/` |
| Antigravity | `.agents/skills/issre-writing-style/` | `~/.gemini/config/skills/issre-writing-style/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/issre/skills/issre-writing-style ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/issre/skills/issre-writing-style ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/issre/skills/issre-writing-style ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://easychair.org/cfp/ISSRE2026 and to follow that page when they disagree.
