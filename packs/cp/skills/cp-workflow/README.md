# cp-workflow

Use when planning a CP submission cycle from abstract registration to camera-ready, using the 2026 dates (abstract 28 February, paper 7 March, single rebuttal 9 to 12 April, notification 30 April, camera-ready 7 May) as a template. Builds a backward plan. Does not state next year's dates.

Venue: **CP** (Constraint programming).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/cp-workflow/` | `~/.claude/skills/cp-workflow/` |
| Codex | `.agents/skills/cp-workflow/` | `~/.agents/skills/cp-workflow/` |
| Antigravity | `.agents/skills/cp-workflow/` | `~/.gemini/config/skills/cp-workflow/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/cp/skills/cp-workflow ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/cp/skills/cp-workflow ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/cp/skills/cp-workflow ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://satlive.org/2026/01/20/cp26-cfp.html and to follow that page when they disagree.
