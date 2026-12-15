# cp-artifact

Use when packaging code, models and data for a CP paper. The 2026 call describes no artifact-evaluation track, so this covers an anonymised mirror at submission, a persistent archive after acceptance and a reader-ready README. Does not claim a badge.

Venue: **CP** (Constraint programming).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/cp-artifact/` | `~/.claude/skills/cp-artifact/` |
| Codex | `.agents/skills/cp-artifact/` | `~/.agents/skills/cp-artifact/` |
| Antigravity | `.agents/skills/cp-artifact/` | `~/.gemini/config/skills/cp-artifact/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/cp/skills/cp-artifact ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/cp/skills/cp-artifact ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/cp/skills/cp-artifact ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://satlive.org/2026/01/20/cp26-cfp.html and to follow that page when they disagree.
