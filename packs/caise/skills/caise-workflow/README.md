# caise-workflow

Use when planning the CAiSE 2027 cycle: the mandatory firm abstract on 4 November 2026, the firm paper deadline on 15 November, notification on 10 February 2027 and camera-ready on 15 March. Builds a backward plan. Does not extend any deadline.

Venue: **CAiSE** (Information systems engineering).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/caise-workflow/` | `~/.claude/skills/caise-workflow/` |
| Codex | `.agents/skills/caise-workflow/` | `~/.agents/skills/caise-workflow/` |
| Antigravity | `.agents/skills/caise-workflow/` | `~/.gemini/config/skills/caise-workflow/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/caise/skills/caise-workflow ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/caise/skills/caise-workflow ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/caise/skills/caise-workflow ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://caise2027seville.org/calls/papers/ and to follow that page when they disagree.
