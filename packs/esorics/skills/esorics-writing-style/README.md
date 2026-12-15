# esorics-writing-style

Use when drafting an ESORICS paper: English, Springer LNCS template (LaTeX or Word), 16 pages at 10 point and 20 pages at most with references and appendices, readable without appendices. The call gives no further style rule. Does not write the text.

Venue: **ESORICS** (Computer security and privacy).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/esorics-writing-style/` | `~/.claude/skills/esorics-writing-style/` |
| Codex | `.agents/skills/esorics-writing-style/` | `~/.agents/skills/esorics-writing-style/` |
| Antigravity | `.agents/skills/esorics-writing-style/` | `~/.gemini/config/skills/esorics-writing-style/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/esorics/skills/esorics-writing-style ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/esorics/skills/esorics-writing-style ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/esorics/skills/esorics-writing-style ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://easychair.org/cfp/ESORICS-2026 and to follow that page when they disagree.
