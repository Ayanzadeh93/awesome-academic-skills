# icdt-artifact

Use when asked about ICDT artifact evaluation: the call describes none and asks only that Database Theory in Action papers point to tools and repositories. Says what is and is not stated. Does not invent an artifact process.

Venue: **ICDT** (Database theory).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/icdt-artifact/` | `~/.claude/skills/icdt-artifact/` |
| Codex | `.agents/skills/icdt-artifact/` | `~/.agents/skills/icdt-artifact/` |
| Antigravity | `.agents/skills/icdt-artifact/` | `~/.gemini/config/skills/icdt-artifact/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/icdt/skills/icdt-artifact ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/icdt/skills/icdt-artifact ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/icdt/skills/icdt-artifact ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://edbticdt2027.github.io/contents/ICDT_CFP.html and to follow that page when they disagree.
