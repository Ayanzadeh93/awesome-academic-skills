# foga-review-process

Use when anticipating FOGA reviews: double-blind review judged on originality, correctness, clarity, significance and presentation, no rebuttal and final decisions that cannot be appealed. Does not predict outcomes.

Venue: **FOGA** (Evolutionary computation theory).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/foga-review-process/` | `~/.claude/skills/foga-review-process/` |
| Codex | `.agents/skills/foga-review-process/` | `~/.agents/skills/foga-review-process/` |
| Antigravity | `.agents/skills/foga-review-process/` | `~/.gemini/config/skills/foga-review-process/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/foga/skills/foga-review-process ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/foga/skills/foga-review-process ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/foga/skills/foga-review-process ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://naco.liacs.nl/foga2025/submission and to follow that page when they disagree.
