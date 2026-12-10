# icsa-submission

Use when auditing the final ICSA PDF and EasyChair entry: IEEE format, 10 pages including appendices plus 2 for references, double-anonymous text, AI-text guidelines, the anonymised artifact draft and the frozen author list. Reports blockers. Does not edit the paper.

Venue: **ICSA** (Software architecture).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/icsa-submission/` | `~/.claude/skills/icsa-submission/` |
| Codex | `.agents/skills/icsa-submission/` | `~/.agents/skills/icsa-submission/` |
| Antigravity | `.agents/skills/icsa-submission/` | `~/.gemini/config/skills/icsa-submission/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/icsa/skills/icsa-submission ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/icsa/skills/icsa-submission ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/icsa/skills/icsa-submission ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://conf.researchr.org/track/icsa-2027/icsa-2027-papers and to follow that page when they disagree.
