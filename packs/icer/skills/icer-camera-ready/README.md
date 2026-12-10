# icer-camera-ready

Use when preparing an accepted ICER paper for the ACM Digital Library through TAPS: submitting source files not a PDF, deanonymising, ORCIDs, open access charges and the final deadline. Does not state a final page limit, which the call does not give.

Venue: **ICER** (Computing education research).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/icer-camera-ready/` | `~/.claude/skills/icer-camera-ready/` |
| Codex | `.agents/skills/icer-camera-ready/` | `~/.agents/skills/icer-camera-ready/` |
| Antigravity | `.agents/skills/icer-camera-ready/` | `~/.gemini/config/skills/icer-camera-ready/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/icer/skills/icer-camera-ready ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/icer/skills/icer-camera-ready ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/icer/skills/icer-camera-ready ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://icer2026.acm.org/track/icer-2026-papers and to follow that page when they disagree.
