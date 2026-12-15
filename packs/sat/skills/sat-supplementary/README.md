# sat-supplementary

Use when deciding what goes in the SAT body, the appendices and the single-file supplement. The call says reviewers need not read appendices and consult the supplement at their discretion. Gives a placement table. Does not state an appendix page limit, which the call does not give.

Venue: **SAT** (Satisfiability).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/sat-supplementary/` | `~/.claude/skills/sat-supplementary/` |
| Codex | `.agents/skills/sat-supplementary/` | `~/.agents/skills/sat-supplementary/` |
| Antigravity | `.agents/skills/sat-supplementary/` | `~/.gemini/config/skills/sat-supplementary/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/sat/skills/sat-supplementary ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/sat/skills/sat-supplementary ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/sat/skills/sat-supplementary ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://satisfiability.org/SAT26/pages/cfp and to follow that page when they disagree.
