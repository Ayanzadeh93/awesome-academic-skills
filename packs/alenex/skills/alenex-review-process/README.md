# alenex-review-process

Use when anticipating ALENEX reviews: lightweight double-blind review by committee members and subreviewers, evaluation of validity, quality and relevance, conflict declaration at registration and the absence of a stated rebuttal. Does not predict scores.

Venue: **ALENEX** (Algorithm engineering).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/alenex-review-process/` | `~/.claude/skills/alenex-review-process/` |
| Codex | `.agents/skills/alenex-review-process/` | `~/.agents/skills/alenex-review-process/` |
| Antigravity | `.agents/skills/alenex-review-process/` | `~/.gemini/config/skills/alenex-review-process/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/alenex/skills/alenex-review-process ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/alenex/skills/alenex-review-process ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/alenex/skills/alenex-review-process ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://easychair.org/cfp/ALENEX26 and to follow that page when they disagree.
