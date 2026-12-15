# issre-reproducibility

Use when preparing ISSRE results for repeatability: the call encourages transparency, reproducibility and replicability, disclosure of data, and artifact evaluation for accepted papers with badges. Lists what to release. Does not host files.

Venue: **ISSRE** (Software reliability engineering).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/issre-reproducibility/` | `~/.claude/skills/issre-reproducibility/` |
| Codex | `.agents/skills/issre-reproducibility/` | `~/.agents/skills/issre-reproducibility/` |
| Antigravity | `.agents/skills/issre-reproducibility/` | `~/.gemini/config/skills/issre-reproducibility/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/issre/skills/issre-reproducibility ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/issre/skills/issre-reproducibility ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/issre/skills/issre-reproducibility ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://easychair.org/cfp/ISSRE2026 and to follow that page when they disagree.
