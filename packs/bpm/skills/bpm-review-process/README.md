# bpm-review-process

Use when you need to know how a BPM paper is reviewed: three tracks with separate chairs and program committees, double-blind review, the artifact-availability item in the review form, the BPM Forum route and awards. States what the call does not say. Does not predict outcomes.

Venue: **BPM** (Business process management).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/bpm-review-process/` | `~/.claude/skills/bpm-review-process/` |
| Codex | `.agents/skills/bpm-review-process/` | `~/.agents/skills/bpm-review-process/` |
| Antigravity | `.agents/skills/bpm-review-process/` | `~/.gemini/config/skills/bpm-review-process/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/bpm/skills/bpm-review-process ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/bpm/skills/bpm-review-process ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/bpm/skills/bpm-review-process ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://www.yorku.ca/events/bpm2026/calls/call-for-research-papers/ and to follow that page when they disagree.
