# cp-oral

Use when preparing a CP talk: both full and short papers get presentation time, the audience mixes solver builders, modellers, OR and ML researchers, and application talks need a lesson. Does not state a talk length, which the call does not give.

Venue: **CP** (Constraint programming).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/cp-oral/` | `~/.claude/skills/cp-oral/` |
| Codex | `.agents/skills/cp-oral/` | `~/.agents/skills/cp-oral/` |
| Antigravity | `.agents/skills/cp-oral/` | `~/.gemini/config/skills/cp-oral/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/cp/skills/cp-oral ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/cp/skills/cp-oral ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/cp/skills/cp-oral ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://satlive.org/2026/01/20/cp26-cfp.html and to follow that page when they disagree.
