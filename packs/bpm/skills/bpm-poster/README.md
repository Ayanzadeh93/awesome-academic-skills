# bpm-poster

Use when making a poster for BPM, whether in a poster session of the programme or for a Forum paper. One claim, one process picture, a spoken tour and a QR code to the archive. The 2026 research call describes no poster track, so follow the programme. Does not assume a board size.

Venue: **BPM** (Business process management).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/bpm-poster/` | `~/.claude/skills/bpm-poster/` |
| Codex | `.agents/skills/bpm-poster/` | `~/.agents/skills/bpm-poster/` |
| Antigravity | `.agents/skills/bpm-poster/` | `~/.gemini/config/skills/bpm-poster/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/bpm/skills/bpm-poster ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/bpm/skills/bpm-poster ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/bpm/skills/bpm-poster ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://www.yorku.ca/events/bpm2026/calls/call-for-research-papers/ and to follow that page when they disagree.
