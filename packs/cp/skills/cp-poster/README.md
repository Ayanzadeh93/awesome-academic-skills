# cp-poster

Use when making a poster for CP or a FLoC session of a CP result. One claim, one plot, a spoken tour and grey-scale-safe figures. The 2026 call describes no poster track, so follow the session's instructions. Does not assume a board size.

Venue: **CP** (Constraint programming).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/cp-poster/` | `~/.claude/skills/cp-poster/` |
| Codex | `.agents/skills/cp-poster/` | `~/.agents/skills/cp-poster/` |
| Antigravity | `.agents/skills/cp-poster/` | `~/.gemini/config/skills/cp-poster/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/cp/skills/cp-poster ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/cp/skills/cp-poster ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/cp/skills/cp-poster ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://satlive.org/2026/01/20/cp26-cfp.html and to follow that page when they disagree.
