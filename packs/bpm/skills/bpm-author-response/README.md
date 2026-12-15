# bpm-author-response

Use when a BPM decision arrives and you ask whether a rebuttal exists. The 2026 call describes no author response, so this covers reading the reviews, the BPM Forum invitation, revising for camera-ready and contacting the chairs. Does not invent a response form.

Venue: **BPM** (Business process management).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/bpm-author-response/` | `~/.claude/skills/bpm-author-response/` |
| Codex | `.agents/skills/bpm-author-response/` | `~/.agents/skills/bpm-author-response/` |
| Antigravity | `.agents/skills/bpm-author-response/` | `~/.gemini/config/skills/bpm-author-response/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/bpm/skills/bpm-author-response ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/bpm/skills/bpm-author-response ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/bpm/skills/bpm-author-response ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://www.yorku.ca/events/bpm2026/calls/call-for-research-papers/ and to follow that page when they disagree.
