# itc-workflow

Use when planning an ITC submission against the 2027 schedule: title and abstract first, the final PDF a month later, notification in June, posters in July, and the 2026 dates for comparison. Plans backwards from the dates. Does not write the paper.

Venue: **ITC** (Electronic test).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/itc-workflow/` | `~/.claude/skills/itc-workflow/` |
| Codex | `.agents/skills/itc-workflow/` | `~/.agents/skills/itc-workflow/` |
| Antigravity | `.agents/skills/itc-workflow/` | `~/.gemini/config/skills/itc-workflow/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/itc/skills/itc-workflow ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/itc/skills/itc-workflow ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/itc/skills/itc-workflow ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://www.itctestweek.org/wp-content/uploads/2026/10/ITC_2027_CFP_v2026Oct10.pdf and to follow that page when they disagree.
