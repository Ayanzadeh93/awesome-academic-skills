# gd-camera-ready

Use when preparing the GD camera-ready due 29 July in the 2026 cycle for papers and posters: open-access LIPIcs, extra space after acceptance, authors restored, declarations kept and an on-site presenter. The call states no final page limit. Does not edit the paper.

Venue: **GD** (Graph drawing and network visualization).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/gd-camera-ready/` | `~/.claude/skills/gd-camera-ready/` |
| Codex | `.agents/skills/gd-camera-ready/` | `~/.agents/skills/gd-camera-ready/` |
| Antigravity | `.agents/skills/gd-camera-ready/` | `~/.gemini/config/skills/gd-camera-ready/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/gd/skills/gd-camera-ready ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/gd/skills/gd-camera-ready ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/gd/skills/gd-camera-ready ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://graphdrawing.github.io/gd2026/pages/cfp and to follow that page when they disagree.
