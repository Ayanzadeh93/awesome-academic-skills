# ppsn-poster

Use when designing the PPSN poster, the main way every accepted paper is presented: DIN A0 portrait, one claim, an algorithm picture, a convergence or performance plot, a QR code to the archive and a spoken tour. Based on the 2026 instructions. Does not assume other dimensions.

Venue: **PPSN** (Evolutionary computation).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/ppsn-poster/` | `~/.claude/skills/ppsn-poster/` |
| Codex | `.agents/skills/ppsn-poster/` | `~/.agents/skills/ppsn-poster/` |
| Antigravity | `.agents/skills/ppsn-poster/` | `~/.gemini/config/skills/ppsn-poster/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/ppsn/skills/ppsn-poster ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/ppsn/skills/ppsn-poster ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/ppsn/skills/ppsn-poster ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://ppsn2026.disi.unitn.it/ and to follow that page when they disagree.
