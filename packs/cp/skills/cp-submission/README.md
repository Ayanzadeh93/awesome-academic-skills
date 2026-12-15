# cp-submission

Use when auditing the final CP PDF and HotCRP entry: LIPIcs, 15 or 8 pages excluding references and appendices, marked appendices of at most 6 or 3 pages, no identifying text or links, the 150-word abstract and one-track rule. Reports blockers. Does not edit the paper.

Venue: **CP** (Constraint programming).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/cp-submission/` | `~/.claude/skills/cp-submission/` |
| Codex | `.agents/skills/cp-submission/` | `~/.agents/skills/cp-submission/` |
| Antigravity | `.agents/skills/cp-submission/` | `~/.gemini/config/skills/cp-submission/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/cp/skills/cp-submission ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/cp/skills/cp-submission ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/cp/skills/cp-submission ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://satlive.org/2026/01/20/cp26-cfp.html and to follow that page when they disagree.
