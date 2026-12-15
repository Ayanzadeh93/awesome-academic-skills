# mswim-writing-style

Use when drafting an MSWiM paper: the call asks for high-quality original work emphasizing rigorous performance evaluation, with full papers presenting new research and short papers for early ideas, and states no template or style rule. Does not write the text.

Venue: **MSWiM** (Wireless and mobile systems).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/mswim-writing-style/` | `~/.claude/skills/mswim-writing-style/` |
| Codex | `.agents/skills/mswim-writing-style/` | `~/.agents/skills/mswim-writing-style/` |
| Antigravity | `.agents/skills/mswim-writing-style/` | `~/.gemini/config/skills/mswim-writing-style/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/mswim/skills/mswim-writing-style ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/mswim/skills/mswim-writing-style ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/mswim/skills/mswim-writing-style ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://easychair.org/cfp/MSWIM-2026 and to follow that page when they disagree.
