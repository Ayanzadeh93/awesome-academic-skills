# seams-experiments

Use when planning or auditing the evidence in a SEAMS paper: scenarios and uncertainty, baselines, repeated runs of adaptive behaviour, guarantees versus measurements, case studies, and the criteria that differ by paper type. Does not run anything.

Venue: **SEAMS** (Self-adaptive and self-managing systems).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/seams-experiments/` | `~/.claude/skills/seams-experiments/` |
| Codex | `.agents/skills/seams-experiments/` | `~/.agents/skills/seams-experiments/` |
| Antigravity | `.agents/skills/seams-experiments/` | `~/.gemini/config/skills/seams-experiments/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/seams/skills/seams-experiments ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/seams/skills/seams-experiments ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/seams/skills/seams-experiments ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://conf.researchr.org/track/seams-2027/seams-2027-research-track and to follow that page when they disagree.
