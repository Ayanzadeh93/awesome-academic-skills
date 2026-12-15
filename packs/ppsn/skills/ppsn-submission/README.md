# ppsn-submission

Use when auditing the final PPSN PDF: Springer LNCS, 14 pages excluding references, single-blind so names stay, a clean reference list, a cited supplement and awareness of the Springer AI Authorship Policy. Reports blockers. Does not edit the paper.

Venue: **PPSN** (Evolutionary computation).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/ppsn-submission/` | `~/.claude/skills/ppsn-submission/` |
| Codex | `.agents/skills/ppsn-submission/` | `~/.agents/skills/ppsn-submission/` |
| Antigravity | `.agents/skills/ppsn-submission/` | `~/.gemini/config/skills/ppsn-submission/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/ppsn/skills/ppsn-submission ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/ppsn/skills/ppsn-submission ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/ppsn/skills/ppsn-submission ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://ppsn2026.disi.unitn.it/ and to follow that page when they disagree.
