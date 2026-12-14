# esem-artifact

Use when preparing the artifacts of an ESEM paper: the call has no separate artifact evaluation track, so artifacts are shared and described through the Data Availability section, with a permanent identifier or a stable link. Does not state badges, which the call does not mention.

Venue: **ESEM** (Empirical software engineering and measurement).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/esem-artifact/` | `~/.claude/skills/esem-artifact/` |
| Codex | `.agents/skills/esem-artifact/` | `~/.agents/skills/esem-artifact/` |
| Antigravity | `.agents/skills/esem-artifact/` | `~/.gemini/config/skills/esem-artifact/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/esem/skills/esem-artifact ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/esem/skills/esem-artifact ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/esem/skills/esem-artifact ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://conf.researchr.org/track/eseiw-2026/eseiw-2026-esem---technical-track and to follow that page when they disagree.
