# bpm-oral

Use when preparing a BPM talk for an accepted or Forum paper: one author must present, the audience differs by track, and a student author presents for the best student paper. Does not state a talk length, which the call does not give.

Venue: **BPM** (Business process management).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/bpm-oral/` | `~/.claude/skills/bpm-oral/` |
| Codex | `.agents/skills/bpm-oral/` | `~/.agents/skills/bpm-oral/` |
| Antigravity | `.agents/skills/bpm-oral/` | `~/.gemini/config/skills/bpm-oral/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/bpm/skills/bpm-oral ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/bpm/skills/bpm-oral ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/bpm/skills/bpm-oral ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://www.yorku.ca/events/bpm2026/calls/call-for-research-papers/ and to follow that page when they disagree.
