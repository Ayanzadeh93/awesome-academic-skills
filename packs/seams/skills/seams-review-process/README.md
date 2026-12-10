# seams-review-process

Use when you want to know how SEAMS 2027 judges papers: lightweight double-anonymous review by at least three PC members, accept, revision or reject, criteria by paper type, and desk rejection for fabricated references. Explains from the call. Does not forecast a decision.

Venue: **SEAMS** (Self-adaptive and self-managing systems).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/seams-review-process/` | `~/.claude/skills/seams-review-process/` |
| Codex | `.agents/skills/seams-review-process/` | `~/.agents/skills/seams-review-process/` |
| Antigravity | `.agents/skills/seams-review-process/` | `~/.gemini/config/skills/seams-review-process/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/seams/skills/seams-review-process ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/seams/skills/seams-review-process ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/seams/skills/seams-review-process ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://conf.researchr.org/track/seams-2027/seams-2027-research-track and to follow that page when they disagree.
