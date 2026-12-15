# mswim-review-process

Use when anticipating MSWiM reviews: papers are reviewed by technical program committee members and other active experts for quality and relevance, in a highly selective venue, with no review form, scale, anonymity rule or rebuttal stated. Does not predict scores.

Venue: **MSWiM** (Wireless and mobile systems).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/mswim-review-process/` | `~/.claude/skills/mswim-review-process/` |
| Codex | `.agents/skills/mswim-review-process/` | `~/.agents/skills/mswim-review-process/` |
| Antigravity | `.agents/skills/mswim-review-process/` | `~/.gemini/config/skills/mswim-review-process/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/mswim/skills/mswim-review-process ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/mswim/skills/mswim-review-process ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/mswim/skills/mswim-review-process ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://easychair.org/cfp/MSWIM-2026 and to follow that page when they disagree.
