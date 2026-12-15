# icws-poster

Use when asked about posters at ICWS: the 2026 pages describe regular, short, work-in-progress, invited and workshop papers but no poster session or poster track. This skill says what is not stated, and points to the 3-page WIP type. Does not invent a poster track.

Venue: **ICWS** (Web and service computing).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/icws-poster/` | `~/.claude/skills/icws-poster/` |
| Codex | `.agents/skills/icws-poster/` | `~/.agents/skills/icws-poster/` |
| Antigravity | `.agents/skills/icws-poster/` | `~/.gemini/config/skills/icws-poster/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/icws/skills/icws-poster ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/icws/skills/icws-poster ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/icws/skills/icws-poster ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://services.conferences.computer.org/2026/icws/icws-call-for-papers/ and to follow that page when they disagree.
