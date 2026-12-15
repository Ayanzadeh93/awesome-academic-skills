# er-reproducibility

Use when making an ER paper reproducible: the call asks only for anonymized code and supplementary material, with no artifact track described. This skill lists what to document and what the call does not state. Does not run the code.

Venue: **ER** (Conceptual modeling).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/er-reproducibility/` | `~/.claude/skills/er-reproducibility/` |
| Codex | `.agents/skills/er-reproducibility/` | `~/.agents/skills/er-reproducibility/` |
| Antigravity | `.agents/skills/er-reproducibility/` | `~/.gemini/config/skills/er-reproducibility/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/er/skills/er-reproducibility ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/er/skills/er-reproducibility ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/er/skills/er-reproducibility ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://er2026.org/cfp.html and to follow that page when they disagree.
