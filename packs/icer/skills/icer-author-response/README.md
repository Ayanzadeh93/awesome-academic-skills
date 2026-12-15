# icer-author-response

Use when you receive ICER decisions: the 2026 process has no rebuttal, but conditional acceptance gives one week for minor revisions. Covers how to read a meta-review, how to respond to conditions, and what to do after rejection. Does not invent a response window.

Venue: **ICER** (Computing education research).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/icer-author-response/` | `~/.claude/skills/icer-author-response/` |
| Codex | `.agents/skills/icer-author-response/` | `~/.agents/skills/icer-author-response/` |
| Antigravity | `.agents/skills/icer-author-response/` | `~/.gemini/config/skills/icer-author-response/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/icer/skills/icer-author-response ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/icer/skills/icer-author-response ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/icer/skills/icer-author-response ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://icer2026.acm.org/track/icer-2026-papers and to follow that page when they disagree.
