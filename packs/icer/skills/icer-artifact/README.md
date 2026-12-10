# icer-artifact

Use when releasing instruments, codebooks, course materials or software for an ICER paper, anonymously for review and openly after acceptance, with student privacy in mind. Does not claim an ICER artifact evaluation or badges exist.

Venue: **ICER** (Computing education research).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/icer-artifact/` | `~/.claude/skills/icer-artifact/` |
| Codex | `.agents/skills/icer-artifact/` | `~/.agents/skills/icer-artifact/` |
| Antigravity | `.agents/skills/icer-artifact/` | `~/.gemini/config/skills/icer-artifact/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/icer/skills/icer-artifact ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/icer/skills/icer-artifact ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/icer/skills/icer-artifact ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://icer2026.acm.org/track/icer-2026-papers and to follow that page when they disagree.
