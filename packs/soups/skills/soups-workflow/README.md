# soups-workflow

Use when planning a SOUPS submission backward from the deadlines: mandatory registration a week before the paper, the early-rejection round, the response week, notification and final files, with ethics clearance timed ahead. Does not set this year's dates.

Venue: **SOUPS** (Usable privacy and security).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/soups-workflow/` | `~/.claude/skills/soups-workflow/` |
| Codex | `.agents/skills/soups-workflow/` | `~/.agents/skills/soups-workflow/` |
| Antigravity | `.agents/skills/soups-workflow/` | `~/.gemini/config/skills/soups-workflow/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/soups/skills/soups-workflow ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/soups/skills/soups-workflow ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/soups/skills/soups-workflow ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://www.usenix.org/conference/soups2025/call-for-papers and to follow that page when they disagree.
