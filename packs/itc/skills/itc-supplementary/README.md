# itc-supplementary

Use when deciding what extra material accompanies an ITC paper: the call allows an appendix of up to 6 pages only for AI-focused papers, lengths on the authors page include references, and no other supplement is described. Does not trim the paper.

Venue: **ITC** (Electronic test).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/itc-supplementary/` | `~/.claude/skills/itc-supplementary/` |
| Codex | `.agents/skills/itc-supplementary/` | `~/.agents/skills/itc-supplementary/` |
| Antigravity | `.agents/skills/itc-supplementary/` | `~/.gemini/config/skills/itc-supplementary/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/itc/skills/itc-supplementary ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/itc/skills/itc-supplementary ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/itc/skills/itc-supplementary ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://www.itctestweek.org/wp-content/uploads/2026/10/ITC_2027_CFP_v2026Oct10.pdf and to follow that page when they disagree.
