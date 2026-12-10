# seams-reproducibility

Use when making a SEAMS paper verifiable: the verifiability criterion for full papers, anonymised online material during review, the separate artifact track with badges, and what to record for adaptive and learning-based systems. Does not certify results or award badges.

Venue: **SEAMS** (Self-adaptive and self-managing systems).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/seams-reproducibility/` | `~/.claude/skills/seams-reproducibility/` |
| Codex | `.agents/skills/seams-reproducibility/` | `~/.agents/skills/seams-reproducibility/` |
| Antigravity | `.agents/skills/seams-reproducibility/` | `~/.gemini/config/skills/seams-reproducibility/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/seams/skills/seams-reproducibility ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/seams/skills/seams-reproducibility ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/seams/skills/seams-reproducibility ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://conf.researchr.org/track/seams-2027/seams-2027-research-track and to follow that page when they disagree.
