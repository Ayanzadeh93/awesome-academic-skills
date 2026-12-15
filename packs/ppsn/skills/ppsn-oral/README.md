# ppsn-oral

Use when you expect to give an oral talk for a PPSN paper. The 2026 site says all accepted papers are presented in poster sessions, so this covers the short spoken pitch at the poster, tutorials and workshops that do have talks. Does not invent an oral track.

Venue: **PPSN** (Evolutionary computation).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/ppsn-oral/` | `~/.claude/skills/ppsn-oral/` |
| Codex | `.agents/skills/ppsn-oral/` | `~/.agents/skills/ppsn-oral/` |
| Antigravity | `.agents/skills/ppsn-oral/` | `~/.gemini/config/skills/ppsn-oral/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/ppsn/skills/ppsn-oral ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/ppsn/skills/ppsn-oral ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/ppsn/skills/ppsn-oral ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://ppsn2026.disi.unitn.it/ and to follow that page when they disagree.
