# sat-poster

Use when making a poster for SAT or a co-located FLoC session of a SAT result. One claim, one plot, a spoken tour. The 2026 call describes no poster track, so follow the instructions of the session you present in. Does not assume a board size.

Venue: **SAT** (Satisfiability).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/sat-poster/` | `~/.claude/skills/sat-poster/` |
| Codex | `.agents/skills/sat-poster/` | `~/.agents/skills/sat-poster/` |
| Antigravity | `.agents/skills/sat-poster/` | `~/.gemini/config/skills/sat-poster/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/sat/skills/sat-poster ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/sat/skills/sat-poster ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/sat/skills/sat-poster ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://satisfiability.org/SAT26/pages/cfp and to follow that page when they disagree.
