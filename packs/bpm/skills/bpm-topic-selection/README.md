# bpm-topic-selection

Use when deciding which BPM track fits a paper: Foundations, Engineering or Management, each with its own criteria, chair and program committee. Maps a contribution to the track's stated tests and audience. Based on the 2026 call. Does not judge whether the idea is good.

Venue: **BPM** (Business process management).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/bpm-topic-selection/` | `~/.claude/skills/bpm-topic-selection/` |
| Codex | `.agents/skills/bpm-topic-selection/` | `~/.agents/skills/bpm-topic-selection/` |
| Antigravity | `.agents/skills/bpm-topic-selection/` | `~/.gemini/config/skills/bpm-topic-selection/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/bpm/skills/bpm-topic-selection ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/bpm/skills/bpm-topic-selection ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/bpm/skills/bpm-topic-selection ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://www.yorku.ca/events/bpm2026/calls/call-for-research-papers/ and to follow that page when they disagree.
