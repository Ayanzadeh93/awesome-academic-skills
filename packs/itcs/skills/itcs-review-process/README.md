# itcs-review-process

Use when anticipating ITCS reviews: lightweight double-blind, confidential submissions, PC-authored papers with no advantage, a premium on simple writing and the policies on parallel submission and AI use by authors. The page gives no review form or rebuttal. Does not predict scores.

Venue: **ITCS** (Theoretical computer science).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/itcs-review-process/` | `~/.claude/skills/itcs-review-process/` |
| Codex | `.agents/skills/itcs-review-process/` | `~/.agents/skills/itcs-review-process/` |
| Antigravity | `.agents/skills/itcs-review-process/` | `~/.gemini/config/skills/itcs-review-process/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/itcs/skills/itcs-review-process ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/itcs/skills/itcs-review-process ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/itcs/skills/itcs-review-process ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://itcs-conf.org/ and to follow that page when they disagree.
