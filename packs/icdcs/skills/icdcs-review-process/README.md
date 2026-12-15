# icdcs-review-process

Use when anticipating ICDCS reviews: double-blind review by a track-structured program committee, desk rejection for overlong or small-font papers, and no review count, score scale or criteria in the call. Says what is and is not stated. Does not predict scores.

Venue: **ICDCS** (Distributed computing).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/icdcs-review-process/` | `~/.claude/skills/icdcs-review-process/` |
| Codex | `.agents/skills/icdcs-review-process/` | `~/.agents/skills/icdcs-review-process/` |
| Antigravity | `.agents/skills/icdcs-review-process/` | `~/.gemini/config/skills/icdcs-review-process/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/icdcs/skills/icdcs-review-process ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/icdcs/skills/icdcs-review-process ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/icdcs/skills/icdcs-review-process ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://icdcs2026.icdcs.org/calls/call-for-papers/ and to follow that page when they disagree.
