# esorics-author-response

Use when answering ESORICS reviews: the call text states no rebuttal, response window, length or format. Says what is and is not stated and how to proceed. Does not write the response.

Venue: **ESORICS** (Computer security and privacy).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/esorics-author-response/` | `~/.claude/skills/esorics-author-response/` |
| Codex | `.agents/skills/esorics-author-response/` | `~/.agents/skills/esorics-author-response/` |
| Antigravity | `.agents/skills/esorics-author-response/` | `~/.gemini/config/skills/esorics-author-response/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/esorics/skills/esorics-author-response ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/esorics/skills/esorics-author-response ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/esorics/skills/esorics-author-response ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://easychair.org/cfp/ESORICS-2026 and to follow that page when they disagree.
