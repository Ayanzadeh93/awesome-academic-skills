# sat-reproducibility

Use when making a SAT result reproducible: data and implementation shared with the submission, the supplement format, tool-paper artifact and manual, pinned solver versions and checkable answers. Does not guarantee acceptance of any badge, since the call describes none.

Venue: **SAT** (Satisfiability).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/sat-reproducibility/` | `~/.claude/skills/sat-reproducibility/` |
| Codex | `.agents/skills/sat-reproducibility/` | `~/.agents/skills/sat-reproducibility/` |
| Antigravity | `.agents/skills/sat-reproducibility/` | `~/.gemini/config/skills/sat-reproducibility/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/sat/skills/sat-reproducibility ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/sat/skills/sat-reproducibility ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/sat/skills/sat-reproducibility ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://satisfiability.org/SAT26/pages/cfp and to follow that page when they disagree.
