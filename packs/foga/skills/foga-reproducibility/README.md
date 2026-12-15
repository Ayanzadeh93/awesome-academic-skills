# foga-reproducibility

Use when making a FOGA paper's results repeatable: the call welcomes supplementary material that is not essential and describes no artifact or code policy. Lists what to record. Does not host files.

Venue: **FOGA** (Evolutionary computation theory).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/foga-reproducibility/` | `~/.claude/skills/foga-reproducibility/` |
| Codex | `.agents/skills/foga-reproducibility/` | `~/.agents/skills/foga-reproducibility/` |
| Antigravity | `.agents/skills/foga-reproducibility/` | `~/.gemini/config/skills/foga-reproducibility/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/foga/skills/foga-reproducibility ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/foga/skills/foga-reproducibility ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/foga/skills/foga-reproducibility ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://naco.liacs.nl/foga2025/submission and to follow that page when they disagree.
