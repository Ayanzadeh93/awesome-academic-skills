# bpm-reproducibility

Use when making a BPM paper reproducible under the conference's open science principles: artifact links in the manuscript, the reviewer form item on availability, the explanation if you cannot share, public repositories with licences and the Artifacts Available badge. Does not promise the badge.

Venue: **BPM** (Business process management).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/bpm-reproducibility/` | `~/.claude/skills/bpm-reproducibility/` |
| Codex | `.agents/skills/bpm-reproducibility/` | `~/.agents/skills/bpm-reproducibility/` |
| Antigravity | `.agents/skills/bpm-reproducibility/` | `~/.gemini/config/skills/bpm-reproducibility/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/bpm/skills/bpm-reproducibility ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/bpm/skills/bpm-reproducibility ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/bpm/skills/bpm-reproducibility ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://www.yorku.ca/events/bpm2026/calls/call-for-research-papers/ and to follow that page when they disagree.
