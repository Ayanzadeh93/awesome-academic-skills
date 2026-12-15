# icer-review-process

Use when you want to know how ICER judges papers: double-anonymous review, at least three reviewers and a meta-reviewer, the four review criteria, conditional accept, desk rejection and no acceptance quota. Explains from the 2026 guidelines. Does not forecast a decision.

Venue: **ICER** (Computing education research).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/icer-review-process/` | `~/.claude/skills/icer-review-process/` |
| Codex | `.agents/skills/icer-review-process/` | `~/.agents/skills/icer-review-process/` |
| Antigravity | `.agents/skills/icer-review-process/` | `~/.gemini/config/skills/icer-review-process/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/icer/skills/icer-review-process ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/icer/skills/icer-review-process ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/icer/skills/icer-review-process ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://icer2026.acm.org/track/icer-2026-papers and to follow that page when they disagree.
