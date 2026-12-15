# gd-oral

Use when preparing the GD talk: a standard slot for long papers, a shorter one for short papers, on-site presentation by one author, at most four remote presentations requested at submission, and the Best Presentation Award. The call gives no talk length. Does not state a duration.

Venue: **GD** (Graph drawing and network visualization).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/gd-oral/` | `~/.claude/skills/gd-oral/` |
| Codex | `.agents/skills/gd-oral/` | `~/.agents/skills/gd-oral/` |
| Antigravity | `.agents/skills/gd-oral/` | `~/.gemini/config/skills/gd-oral/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/gd/skills/gd-oral ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/gd/skills/gd-oral ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/gd/skills/gd-oral ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://graphdrawing.github.io/gd2026/pages/cfp and to follow that page when they disagree.
