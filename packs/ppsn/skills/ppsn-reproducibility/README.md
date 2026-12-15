# ppsn-reproducibility

Use when making a PPSN result reproducible: code, configurations, seeds and raw results hosted separately, for example on Zenodo, and cited in the paper, as the site suggests for supplementary material. The pages read describe no artifact-evaluation process. Does not promise a badge.

Venue: **PPSN** (Evolutionary computation).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/ppsn-reproducibility/` | `~/.claude/skills/ppsn-reproducibility/` |
| Codex | `.agents/skills/ppsn-reproducibility/` | `~/.agents/skills/ppsn-reproducibility/` |
| Antigravity | `.agents/skills/ppsn-reproducibility/` | `~/.gemini/config/skills/ppsn-reproducibility/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/ppsn/skills/ppsn-reproducibility ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/ppsn/skills/ppsn-reproducibility ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/ppsn/skills/ppsn-reproducibility ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://ppsn2026.disi.unitn.it/ and to follow that page when they disagree.
