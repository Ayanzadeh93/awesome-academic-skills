# aied-poster

Use when designing the poster for an AIED short paper accepted as a poster, or a companion poster for a talk: one learning claim, one figure, and a spoken tour for researchers and teachers. Does not assume a board size, which the call does not state.

Venue: **AIED** (Artificial intelligence in education).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/aied-poster/` | `~/.claude/skills/aied-poster/` |
| Codex | `.agents/skills/aied-poster/` | `~/.agents/skills/aied-poster/` |
| Antigravity | `.agents/skills/aied-poster/` | `~/.gemini/config/skills/aied-poster/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/aied/skills/aied-poster ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/aied/skills/aied-poster ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/aied/skills/aied-poster ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://aied-conference.com/2027/call-for-papers/main-track and to follow that page when they disagree.
