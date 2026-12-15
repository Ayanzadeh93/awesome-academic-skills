# ppsn-workflow

Use when planning a PPSN submission cycle with the 2026 dates as a template: paper 18 April after an extension from 28 March, reviews due 20 May, notification 27 May, camera-ready 12 June. Builds a backward plan. Does not state next edition's dates.

Venue: **PPSN** (Evolutionary computation).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/ppsn-workflow/` | `~/.claude/skills/ppsn-workflow/` |
| Codex | `.agents/skills/ppsn-workflow/` | `~/.agents/skills/ppsn-workflow/` |
| Antigravity | `.agents/skills/ppsn-workflow/` | `~/.gemini/config/skills/ppsn-workflow/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/ppsn/skills/ppsn-workflow ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/ppsn/skills/ppsn-workflow ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/ppsn/skills/ppsn-workflow ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://ppsn2026.disi.unitn.it/ and to follow that page when they disagree.
