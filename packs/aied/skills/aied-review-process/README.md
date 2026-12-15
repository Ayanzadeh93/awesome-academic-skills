# aied-review-process

Use when you want to know how AIED 2027 judges papers: double-masked review, how full papers can be accepted as short papers and short papers as posters, area of interest, ethics and what the call does not describe. Explains from the call. Does not forecast a decision.

Venue: **AIED** (Artificial intelligence in education).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/aied-review-process/` | `~/.claude/skills/aied-review-process/` |
| Codex | `.agents/skills/aied-review-process/` | `~/.agents/skills/aied-review-process/` |
| Antigravity | `.agents/skills/aied-review-process/` | `~/.gemini/config/skills/aied-review-process/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/aied/skills/aied-review-process ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/aied/skills/aied-review-process ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/aied/skills/aied-review-process ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://aied-conference.com/2027/call-for-papers/main-track and to follow that page when they disagree.
