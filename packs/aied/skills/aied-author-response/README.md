# aied-author-response

Use when you receive AIED reviews and want to know what to do: the 2027 call describes no author response, so this covers what is stated, how to triage reviews for the camera-ready, and what to do if a paper is moved to short or poster. Does not invent a rebuttal window.

Venue: **AIED** (Artificial intelligence in education).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/aied-author-response/` | `~/.claude/skills/aied-author-response/` |
| Codex | `.agents/skills/aied-author-response/` | `~/.agents/skills/aied-author-response/` |
| Antigravity | `.agents/skills/aied-author-response/` | `~/.gemini/config/skills/aied-author-response/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/aied/skills/aied-author-response ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/aied/skills/aied-author-response ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/aied/skills/aied-author-response ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://aied-conference.com/2027/call-for-papers/main-track and to follow that page when they disagree.
