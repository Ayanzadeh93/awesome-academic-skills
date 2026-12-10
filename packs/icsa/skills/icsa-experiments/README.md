# icsa-experiments

Use when planning or auditing the evidence in an ICSA paper: case studies, surveys and interviews, mining studies, controlled experiments or tool evaluations of an architecture technique, plus threats to validity and verifiability. Does not run anything.

Venue: **ICSA** (Software architecture).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/icsa-experiments/` | `~/.claude/skills/icsa-experiments/` |
| Codex | `.agents/skills/icsa-experiments/` | `~/.agents/skills/icsa-experiments/` |
| Antigravity | `.agents/skills/icsa-experiments/` | `~/.gemini/config/skills/icsa-experiments/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/icsa/skills/icsa-experiments ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/icsa/skills/icsa-experiments ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/icsa/skills/icsa-experiments ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://conf.researchr.org/track/icsa-2027/icsa-2027-papers and to follow that page when they disagree.
