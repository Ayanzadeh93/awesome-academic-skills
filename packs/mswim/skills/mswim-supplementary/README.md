# mswim-supplementary

Use when deciding what accompanies an MSWiM paper: the call states no supplementary material, appendix or page-limit rule, so this skill says to confirm on the official site and gives a safe default of a self-contained paper. Does not invent limits.

Venue: **MSWiM** (Wireless and mobile systems).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/mswim-supplementary/` | `~/.claude/skills/mswim-supplementary/` |
| Codex | `.agents/skills/mswim-supplementary/` | `~/.agents/skills/mswim-supplementary/` |
| Antigravity | `.agents/skills/mswim-supplementary/` | `~/.gemini/config/skills/mswim-supplementary/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/mswim/skills/mswim-supplementary ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/mswim/skills/mswim-supplementary ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/mswim/skills/mswim-supplementary ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://easychair.org/cfp/MSWIM-2026 and to follow that page when they disagree.
