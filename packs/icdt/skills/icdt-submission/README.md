# icdt-submission

Use when auditing the final ICDT PDF: LIPIcs style, 15 pages excluding references for regular papers, no authors or acknowledgments, conflicts declared by the abstract date, and CMT upload. Reports blockers before desk rejection. Does not edit.

Venue: **ICDT** (Database theory).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/icdt-submission/` | `~/.claude/skills/icdt-submission/` |
| Codex | `.agents/skills/icdt-submission/` | `~/.agents/skills/icdt-submission/` |
| Antigravity | `.agents/skills/icdt-submission/` | `~/.gemini/config/skills/icdt-submission/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/icdt/skills/icdt-submission ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/icdt/skills/icdt-submission ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/icdt/skills/icdt-submission ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://edbticdt2027.github.io/contents/ICDT_CFP.html and to follow that page when they disagree.
