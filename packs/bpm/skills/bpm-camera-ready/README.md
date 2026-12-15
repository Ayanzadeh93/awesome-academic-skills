# bpm-camera-ready

Use when preparing the BPM camera-ready: Springer LNCS proceedings, identity restored, the Artifacts Available badge for a DOI archive, an author registered to present and the BPM Forum route. Does not state a final page limit, which the call does not give.

Venue: **BPM** (Business process management).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/bpm-camera-ready/` | `~/.claude/skills/bpm-camera-ready/` |
| Codex | `.agents/skills/bpm-camera-ready/` | `~/.agents/skills/bpm-camera-ready/` |
| Antigravity | `.agents/skills/bpm-camera-ready/` | `~/.gemini/config/skills/bpm-camera-ready/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/bpm/skills/bpm-camera-ready ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/bpm/skills/bpm-camera-ready ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/bpm/skills/bpm-camera-ready ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://www.yorku.ca/events/bpm2026/calls/call-for-research-papers/ and to follow that page when they disagree.
