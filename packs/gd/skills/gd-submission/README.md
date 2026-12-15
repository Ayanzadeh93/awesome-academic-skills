# gd-submission

Use when auditing the final GD PDF: gd-lipics-v3 class, the category macro for track and type, the line limit, an anonymous paper or a poster abstract with names, the AI and user-study declarations, and EasyChair. Reports blockers. Does not edit the paper.

Venue: **GD** (Graph drawing and network visualization).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/gd-submission/` | `~/.claude/skills/gd-submission/` |
| Codex | `.agents/skills/gd-submission/` | `~/.agents/skills/gd-submission/` |
| Antigravity | `.agents/skills/gd-submission/` | `~/.gemini/config/skills/gd-submission/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/gd/skills/gd-submission ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/gd/skills/gd-submission ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/gd/skills/gd-submission ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://graphdrawing.github.io/gd2026/pages/cfp and to follow that page when they disagree.
