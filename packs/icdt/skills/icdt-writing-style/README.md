# icdt-writing-style

Use when drafting an ICDT paper: LIPIcs style in English, 15 pages excluding references with a clearly marked appendix read at the committee's discretion, and a Database Theory in Action title prefix. The call gives no further style rules. Does not write the text.

Venue: **ICDT** (Database theory).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/icdt-writing-style/` | `~/.claude/skills/icdt-writing-style/` |
| Codex | `.agents/skills/icdt-writing-style/` | `~/.agents/skills/icdt-writing-style/` |
| Antigravity | `.agents/skills/icdt-writing-style/` | `~/.gemini/config/skills/icdt-writing-style/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/icdt/skills/icdt-writing-style ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/icdt/skills/icdt-writing-style ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/icdt/skills/icdt-writing-style ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://edbticdt2027.github.io/contents/ICDT_CFP.html and to follow that page when they disagree.
