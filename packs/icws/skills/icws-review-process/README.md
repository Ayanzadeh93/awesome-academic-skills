# icws-review-process

Use when anticipating ICWS reviews: double-blind review by at least three program committee members, desk rejection for rule violations, conditional acceptance of a regular paper as a short paper, awards and a journal extension route. The pages give no review form or rebuttal. Does not predict scores.

Venue: **ICWS** (Web and service computing).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/icws-review-process/` | `~/.claude/skills/icws-review-process/` |
| Codex | `.agents/skills/icws-review-process/` | `~/.agents/skills/icws-review-process/` |
| Antigravity | `.agents/skills/icws-review-process/` | `~/.gemini/config/skills/icws-review-process/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/icws/skills/icws-review-process ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/icws/skills/icws-review-process ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/icws/skills/icws-review-process ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://services.conferences.computer.org/2026/icws/icws-call-for-papers/ and to follow that page when they disagree.
