# ijcar-workflow

Use when planning an IJCAR submission backward from the page's dates: abstract a week before the paper, a two-day rebuttal in late March, April notification and a June camera-ready for a July conference. Does not set this year's dates.

Venue: **IJCAR** (Automated reasoning).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/ijcar-workflow/` | `~/.claude/skills/ijcar-workflow/` |
| Codex | `.agents/skills/ijcar-workflow/` | `~/.agents/skills/ijcar-workflow/` |
| Antigravity | `.agents/skills/ijcar-workflow/` | `~/.gemini/config/skills/ijcar-workflow/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/ijcar/skills/ijcar-workflow ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/ijcar/skills/ijcar-workflow ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/ijcar/skills/ijcar-workflow ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://tableaux-conf.github.io/web/ijcar-2026 and to follow that page when they disagree.
