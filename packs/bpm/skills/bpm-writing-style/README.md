# bpm-writing-style

Use when drafting a BPM paper: the required opening abstract content, track-specific voice, third-person self-citation, acknowledgments omitted at submission and moderate, disclosed use of large language models. Based on the 2026 call. Does not rewrite prose for you.

Venue: **BPM** (Business process management).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/bpm-writing-style/` | `~/.claude/skills/bpm-writing-style/` |
| Codex | `.agents/skills/bpm-writing-style/` | `~/.agents/skills/bpm-writing-style/` |
| Antigravity | `.agents/skills/bpm-writing-style/` | `~/.gemini/config/skills/bpm-writing-style/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/bpm/skills/bpm-writing-style ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/bpm/skills/bpm-writing-style ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/bpm/skills/bpm-writing-style ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://www.yorku.ca/events/bpm2026/calls/call-for-research-papers/ and to follow that page when they disagree.
