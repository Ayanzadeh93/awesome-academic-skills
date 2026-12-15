# er-artifact

Use when asked about an artifact track at ER: the 2026 calls describe none. This skill says what the calls state, what they do not, and what to prepare if you want your tool or model reusable, including the Posters and Demos track for tools. Does not invent an artifact process.

Venue: **ER** (Conceptual modeling).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/er-artifact/` | `~/.claude/skills/er-artifact/` |
| Codex | `.agents/skills/er-artifact/` | `~/.agents/skills/er-artifact/` |
| Antigravity | `.agents/skills/er-artifact/` | `~/.gemini/config/skills/er-artifact/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/er/skills/er-artifact ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/er/skills/er-artifact ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/er/skills/er-artifact ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://er2026.org/cfp.html and to follow that page when they disagree.
