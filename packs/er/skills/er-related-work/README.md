# er-related-work

Use when writing related work for an ER submission under double-blind rules: removing self-references and project names, anonymizing code repositories, and comparing with prior modeling languages, methods and tools. Does not search the literature.

Venue: **ER** (Conceptual modeling).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/er-related-work/` | `~/.claude/skills/er-related-work/` |
| Codex | `.agents/skills/er-related-work/` | `~/.agents/skills/er-related-work/` |
| Antigravity | `.agents/skills/er-related-work/` | `~/.gemini/config/skills/er-related-work/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/er/skills/er-related-work ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/er/skills/er-related-work ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/er/skills/er-related-work ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://er2026.org/cfp.html and to follow that page when they disagree.
