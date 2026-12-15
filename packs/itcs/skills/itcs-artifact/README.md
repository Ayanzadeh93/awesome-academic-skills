# itcs-artifact

Use when an ITCS paper has code or computed data and you ask whether an artifact track exists. The 2027 page describes none, so this covers posting code with the full version and the anonymity of links. Does not invent a badge.

Venue: **ITCS** (Theoretical computer science).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/itcs-artifact/` | `~/.claude/skills/itcs-artifact/` |
| Codex | `.agents/skills/itcs-artifact/` | `~/.agents/skills/itcs-artifact/` |
| Antigravity | `.agents/skills/itcs-artifact/` | `~/.gemini/config/skills/itcs-artifact/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/itcs/skills/itcs-artifact ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/itcs/skills/itcs-artifact ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/itcs/skills/itcs-artifact ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://itcs-conf.org/ and to follow that page when they disagree.
