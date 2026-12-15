# mswim-workflow

Use when planning an MSWiM submission: the EasyChair call gives conflicting June deadlines for registration and paper, an October conference week in Paris and no notification or camera-ready dates, so the plan starts from the live call. Does not set this year's dates.

Venue: **MSWiM** (Wireless and mobile systems).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/mswim-workflow/` | `~/.claude/skills/mswim-workflow/` |
| Codex | `.agents/skills/mswim-workflow/` | `~/.agents/skills/mswim-workflow/` |
| Antigravity | `.agents/skills/mswim-workflow/` | `~/.gemini/config/skills/mswim-workflow/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/mswim/skills/mswim-workflow ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/mswim/skills/mswim-workflow ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/mswim/skills/mswim-workflow ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://easychair.org/cfp/MSWIM-2026 and to follow that page when they disagree.
