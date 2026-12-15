# issre-supplementary

Use when deciding what accompanies an ISSRE paper: page limits include references (12 for RES and PER, 6 to 10 for TAR), the call mentions no appendix or supplement rule, and data disclosure is encouraged. Does not trim the paper.

Venue: **ISSRE** (Software reliability engineering).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/issre-supplementary/` | `~/.claude/skills/issre-supplementary/` |
| Codex | `.agents/skills/issre-supplementary/` | `~/.agents/skills/issre-supplementary/` |
| Antigravity | `.agents/skills/issre-supplementary/` | `~/.gemini/config/skills/issre-supplementary/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/issre/skills/issre-supplementary ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/issre/skills/issre-supplementary ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/issre/skills/issre-supplementary ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://easychair.org/cfp/ISSRE2026 and to follow that page when they disagree.
