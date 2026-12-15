# cp-related-work

Use when writing or auditing the related-work section of a CP paper, mapping propagation, search, modelling, OR, SAT and ML neighbours, citing your own work without revealing identity, and comparing with solvers fairly. Does not claim a complete survey.

Venue: **CP** (Constraint programming).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/cp-related-work/` | `~/.claude/skills/cp-related-work/` |
| Codex | `.agents/skills/cp-related-work/` | `~/.agents/skills/cp-related-work/` |
| Antigravity | `.agents/skills/cp-related-work/` | `~/.gemini/config/skills/cp-related-work/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/cp/skills/cp-related-work ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/cp/skills/cp-related-work ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/cp/skills/cp-related-work ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://satlive.org/2026/01/20/cp26-cfp.html and to follow that page when they disagree.
