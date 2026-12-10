# icer-reproducibility

Use when making an ICER paper reproducible or recoverable: methods clear enough to repeat, self-contained text, anonymous external material for codebooks, and replication papers. Does not certify results or claim artifact badges.

Venue: **ICER** (Computing education research).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/icer-reproducibility/` | `~/.claude/skills/icer-reproducibility/` |
| Codex | `.agents/skills/icer-reproducibility/` | `~/.agents/skills/icer-reproducibility/` |
| Antigravity | `.agents/skills/icer-reproducibility/` | `~/.gemini/config/skills/icer-reproducibility/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/icer/skills/icer-reproducibility ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/icer/skills/icer-reproducibility ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/icer/skills/icer-reproducibility ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://icer2026.acm.org/track/icer-2026-papers and to follow that page when they disagree.
