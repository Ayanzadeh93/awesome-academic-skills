# icsoc-review-process

Use when anticipating ICSOC reviews: double-blind review, outcomes of an early round, a final regular-round decision with no resubmission, desk rejection, the reproducibility statement taken into account by reviewers, and an emphasis on service-computing contribution. The call gives no review form. Does not predict scores.

Venue: **ICSOC** (Service-oriented computing).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/icsoc-review-process/` | `~/.claude/skills/icsoc-review-process/` |
| Codex | `.agents/skills/icsoc-review-process/` | `~/.agents/skills/icsoc-review-process/` |
| Antigravity | `.agents/skills/icsoc-review-process/` | `~/.gemini/config/skills/icsoc-review-process/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/icsoc/skills/icsoc-review-process ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/icsoc/skills/icsoc-review-process ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/icsoc/skills/icsoc-review-process ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://icsoc2026.it.p.lodz.pl/call-research-papers.html and to follow that page when they disagree.
