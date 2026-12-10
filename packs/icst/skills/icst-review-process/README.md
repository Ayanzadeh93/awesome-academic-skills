# icst-review-process

Use when you want to know how ICST 2027 judges papers: double-blind review by at least three programme committee members, the new accept, major revision or reject decision, reference screening, generative AI rules for reviewers and desk rejection. Explains from the call. Does not forecast a decision.

Venue: **ICST** (Software testing, verification and validation).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/icst-review-process/` | `~/.claude/skills/icst-review-process/` |
| Codex | `.agents/skills/icst-review-process/` | `~/.agents/skills/icst-review-process/` |
| Antigravity | `.agents/skills/icst-review-process/` | `~/.gemini/config/skills/icst-review-process/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/icst/skills/icst-review-process ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/icst/skills/icst-review-process ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/icst/skills/icst-review-process ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://conf.researchr.org/track/icst-2027/icst-2027-research-papers and to follow that page when they disagree.
