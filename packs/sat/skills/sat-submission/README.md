# sat-submission

Use when auditing the final SAT PDF and form: LIPIcs style, long 9 to 15, short or tool up to 8 pages excluding references and appendices, single-blind, one-file supplement and no AI-generated text. Reports blockers. Does not edit the paper.

Venue: **SAT** (Satisfiability).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/sat-submission/` | `~/.claude/skills/sat-submission/` |
| Codex | `.agents/skills/sat-submission/` | `~/.agents/skills/sat-submission/` |
| Antigravity | `.agents/skills/sat-submission/` | `~/.gemini/config/skills/sat-submission/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/sat/skills/sat-submission ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/sat/skills/sat-submission ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/sat/skills/sat-submission ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://satisfiability.org/SAT26/pages/cfp and to follow that page when they disagree.
