# sat-artifact

Use when preparing the publicly available artifact that the SAT call expects with a tool paper: usage description or manual, versions, licence and an archive with a persistent identifier. The 2026 call describes no separate artifact-evaluation track or badges. Does not promise a badge.

Venue: **SAT** (Satisfiability).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/sat-artifact/` | `~/.claude/skills/sat-artifact/` |
| Codex | `.agents/skills/sat-artifact/` | `~/.agents/skills/sat-artifact/` |
| Antigravity | `.agents/skills/sat-artifact/` | `~/.gemini/config/skills/sat-artifact/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/sat/skills/sat-artifact ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/sat/skills/sat-artifact ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/sat/skills/sat-artifact ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://satisfiability.org/SAT26/pages/cfp and to follow that page when they disagree.
