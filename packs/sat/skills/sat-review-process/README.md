# sat-review-process

Use when you need to know how a SAT paper is reviewed: single-blind review, the same quality standards for long and short papers, reviewers not required to read appendices, the rebuttal and the awards. States what the call does not say. Does not predict outcomes.

Venue: **SAT** (Satisfiability).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/sat-review-process/` | `~/.claude/skills/sat-review-process/` |
| Codex | `.agents/skills/sat-review-process/` | `~/.agents/skills/sat-review-process/` |
| Antigravity | `.agents/skills/sat-review-process/` | `~/.gemini/config/skills/sat-review-process/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/sat/skills/sat-review-process ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/sat/skills/sat-review-process ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/sat/skills/sat-review-process ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://satisfiability.org/SAT26/pages/cfp and to follow that page when they disagree.
