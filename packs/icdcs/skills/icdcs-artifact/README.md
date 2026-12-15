# icdcs-artifact

Use when asked about ICDCS artifact evaluation: the call describes none, only an encouraged anonymised repository link. Says what is and is not stated and how to handle code under double-blind review. Does not invent an artifact process.

Venue: **ICDCS** (Distributed computing).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/icdcs-artifact/` | `~/.claude/skills/icdcs-artifact/` |
| Codex | `.agents/skills/icdcs-artifact/` | `~/.agents/skills/icdcs-artifact/` |
| Antigravity | `.agents/skills/icdcs-artifact/` | `~/.gemini/config/skills/icdcs-artifact/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/icdcs/skills/icdcs-artifact ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/icdcs/skills/icdcs-artifact ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/icdcs/skills/icdcs-artifact ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://icdcs2026.icdcs.org/calls/call-for-papers/ and to follow that page when they disagree.
