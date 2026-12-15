# bpm-artifact

Use when preparing a BPM artifact: the call has no artifact-evaluation committee, but asks for artifact links in the manuscript and awards an Artifacts Available badge for DOI-archived artifacts in the camera-ready. Covers prototypes, datasets and study instruments. Does not claim a Functional or Reusable badge.

Venue: **BPM** (Business process management).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/bpm-artifact/` | `~/.claude/skills/bpm-artifact/` |
| Codex | `.agents/skills/bpm-artifact/` | `~/.agents/skills/bpm-artifact/` |
| Antigravity | `.agents/skills/bpm-artifact/` | `~/.gemini/config/skills/bpm-artifact/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/bpm/skills/bpm-artifact ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/bpm/skills/bpm-artifact ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/bpm/skills/bpm-artifact ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://www.yorku.ca/events/bpm2026/calls/call-for-research-papers/ and to follow that page when they disagree.
