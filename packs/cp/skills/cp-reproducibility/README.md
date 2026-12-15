# cp-reproducibility

Use when making a CP result reproducible under double-blind review: anonymised code and data links, pinned solver and model versions, seeds, raw logs and a build recipe, with a persistent archive after acceptance. The 2026 call describes no artifact evaluation. Does not promise a badge.

Venue: **CP** (Constraint programming).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/cp-reproducibility/` | `~/.claude/skills/cp-reproducibility/` |
| Codex | `.agents/skills/cp-reproducibility/` | `~/.agents/skills/cp-reproducibility/` |
| Antigravity | `.agents/skills/cp-reproducibility/` | `~/.gemini/config/skills/cp-reproducibility/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/cp/skills/cp-reproducibility ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/cp/skills/cp-reproducibility ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/cp/skills/cp-reproducibility ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://satlive.org/2026/01/20/cp26-cfp.html and to follow that page when they disagree.
