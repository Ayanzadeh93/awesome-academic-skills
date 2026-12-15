# ecai-review-process

Use when you want to know how ECAI 2027 judges papers: double-blind review, two phases with early rejection, the author response, reciprocal reviewing, ethics flags and PAIS differences. Explains from the call. Does not forecast a decision.

Venue: **ECAI** (Artificial intelligence).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/ecai-review-process/` | `~/.claude/skills/ecai-review-process/` |
| Codex | `.agents/skills/ecai-review-process/` | `~/.agents/skills/ecai-review-process/` |
| Antigravity | `.agents/skills/ecai-review-process/` | `~/.gemini/config/skills/ecai-review-process/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/ecai/skills/ecai-review-process ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/ecai/skills/ecai-review-process ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/ecai/skills/ecai-review-process ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://ecai2027.org/calls/main-track.html and to follow that page when they disagree.
