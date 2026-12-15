# ppsn-supplementary

Use when deciding what stays in the 14-page PPSN paper and what goes in a separately hosted supplementary document, as the 2026 site suggests, for example on Zenodo. The pages read give no appendix allowance. Does not allow extra pages.

Venue: **PPSN** (Evolutionary computation).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/ppsn-supplementary/` | `~/.claude/skills/ppsn-supplementary/` |
| Codex | `.agents/skills/ppsn-supplementary/` | `~/.agents/skills/ppsn-supplementary/` |
| Antigravity | `.agents/skills/ppsn-supplementary/` | `~/.gemini/config/skills/ppsn-supplementary/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/ppsn/skills/ppsn-supplementary ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/ppsn/skills/ppsn-supplementary ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/ppsn/skills/ppsn-supplementary ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://ppsn2026.disi.unitn.it/ and to follow that page when they disagree.
