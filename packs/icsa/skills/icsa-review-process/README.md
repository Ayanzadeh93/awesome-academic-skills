# icsa-review-process

Use when you want to know how ICSA 2027 judges papers: double-anonymous review for technical papers, the criteria, discussion leaders, the AI system that flags review-guideline breaches and desk rejection. Explains from the call. Does not forecast a decision.

Venue: **ICSA** (Software architecture).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/icsa-review-process/` | `~/.claude/skills/icsa-review-process/` |
| Codex | `.agents/skills/icsa-review-process/` | `~/.agents/skills/icsa-review-process/` |
| Antigravity | `.agents/skills/icsa-review-process/` | `~/.gemini/config/skills/icsa-review-process/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/icsa/skills/icsa-review-process ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/icsa/skills/icsa-review-process ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/icsa/skills/icsa-review-process ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://conf.researchr.org/track/icsa-2027/icsa-2027-papers and to follow that page when they disagree.
