# alenex-reproducibility

Use when preparing ALENEX results for verification: reproducible and verifiable results, an anonymous repository link, a statement of what stays public, the optional artifact evaluation for accepted papers and the full-version rule for material beyond 12 pages. Does not host code.

Venue: **ALENEX** (Algorithm engineering).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/alenex-reproducibility/` | `~/.claude/skills/alenex-reproducibility/` |
| Codex | `.agents/skills/alenex-reproducibility/` | `~/.agents/skills/alenex-reproducibility/` |
| Antigravity | `.agents/skills/alenex-reproducibility/` | `~/.gemini/config/skills/alenex-reproducibility/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/alenex/skills/alenex-reproducibility ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/alenex/skills/alenex-reproducibility ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/alenex/skills/alenex-reproducibility ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://easychair.org/cfp/ALENEX26 and to follow that page when they disagree.
