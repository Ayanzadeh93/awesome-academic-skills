# icdt-workflow

Use when planning an ICDT submission backward from the call: two cycles, each with an abstract date a week before the paper date, a rebuttal only in the second cycle, and a rule against moving a rejected paper to the next cycle. Does not set this year's dates.

Venue: **ICDT** (Database theory).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/icdt-workflow/` | `~/.claude/skills/icdt-workflow/` |
| Codex | `.agents/skills/icdt-workflow/` | `~/.agents/skills/icdt-workflow/` |
| Antigravity | `.agents/skills/icdt-workflow/` | `~/.gemini/config/skills/icdt-workflow/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/icdt/skills/icdt-workflow ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/icdt/skills/icdt-workflow ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/icdt/skills/icdt-workflow ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://edbticdt2027.github.io/contents/ICDT_CFP.html and to follow that page when they disagree.
