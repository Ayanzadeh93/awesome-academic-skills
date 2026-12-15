# sat-related-work

Use when writing or auditing the related-work section of a SAT paper, with solver and encoding comparisons, a tool paper's enhancement over earlier versions and fair citation of competitions and solvers. Does not claim a complete survey.

Venue: **SAT** (Satisfiability).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/sat-related-work/` | `~/.claude/skills/sat-related-work/` |
| Codex | `.agents/skills/sat-related-work/` | `~/.agents/skills/sat-related-work/` |
| Antigravity | `.agents/skills/sat-related-work/` | `~/.gemini/config/skills/sat-related-work/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/sat/skills/sat-related-work ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/sat/skills/sat-related-work ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/sat/skills/sat-related-work ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://satisfiability.org/SAT26/pages/cfp and to follow that page when they disagree.
