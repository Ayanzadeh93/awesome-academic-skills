# gd-writing-style

Use when writing or cutting a GD paper to the line limit: 500 lines for long and 250 for short papers, no et al. in citations, full substantiation of claims, an appendix for overflow and figures that carry the drawing result. Based on the 2026 call. Does not write the paper.

Venue: **GD** (Graph drawing and network visualization).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/gd-writing-style/` | `~/.claude/skills/gd-writing-style/` |
| Codex | `.agents/skills/gd-writing-style/` | `~/.agents/skills/gd-writing-style/` |
| Antigravity | `.agents/skills/gd-writing-style/` | `~/.gemini/config/skills/gd-writing-style/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/gd/skills/gd-writing-style ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/gd/skills/gd-writing-style ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/gd/skills/gd-writing-style ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://graphdrawing.github.io/gd2026/pages/cfp and to follow that page when they disagree.
