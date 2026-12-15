# esorics-submission

Use when auditing the final ESORICS PDF: single English PDF, 16 pages at 10 point and 20 at most with references and appendices, Springer LNCS template, anonymity optional, conflicts declared at submission, at most six papers per author. Reports blockers. Does not edit.

Venue: **ESORICS** (Computer security and privacy).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/esorics-submission/` | `~/.claude/skills/esorics-submission/` |
| Codex | `.agents/skills/esorics-submission/` | `~/.agents/skills/esorics-submission/` |
| Antigravity | `.agents/skills/esorics-submission/` | `~/.gemini/config/skills/esorics-submission/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/esorics/skills/esorics-submission ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/esorics/skills/esorics-submission ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/esorics/skills/esorics-submission ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://easychair.org/cfp/ESORICS-2026 and to follow that page when they disagree.
