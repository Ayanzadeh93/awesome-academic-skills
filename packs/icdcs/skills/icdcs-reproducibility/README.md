# icdcs-reproducibility

Use when preparing ICDCS results for repeatability: the call encourages an anonymised repository link with all source code, scripts and data, and states no checklist or evaluation. Says what to include and how to keep it anonymous. Does not host files.

Venue: **ICDCS** (Distributed computing).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/icdcs-reproducibility/` | `~/.claude/skills/icdcs-reproducibility/` |
| Codex | `.agents/skills/icdcs-reproducibility/` | `~/.agents/skills/icdcs-reproducibility/` |
| Antigravity | `.agents/skills/icdcs-reproducibility/` | `~/.gemini/config/skills/icdcs-reproducibility/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/icdcs/skills/icdcs-reproducibility ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/icdcs/skills/icdcs-reproducibility ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/icdcs/skills/icdcs-reproducibility ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://icdcs2026.icdcs.org/calls/call-for-papers/ and to follow that page when they disagree.
