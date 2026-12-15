# islped-review-process

Use when anticipating ISLPED reviews: double-blind review organized by four tracks, the conflict definitions with a 4-year collaboration and institution window, and the industrial design track's emphasis on lessons learnt. The call gives no review form or rebuttal. Does not predict scores.

Venue: **ISLPED** (Low power electronics and design).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/islped-review-process/` | `~/.claude/skills/islped-review-process/` |
| Codex | `.agents/skills/islped-review-process/` | `~/.agents/skills/islped-review-process/` |
| Antigravity | `.agents/skills/islped-review-process/` | `~/.gemini/config/skills/islped-review-process/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/islped/skills/islped-review-process ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/islped/skills/islped-review-process ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/islped/skills/islped-review-process ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://islped.org/2026/call-for-papers/ and to follow that page when they disagree.
