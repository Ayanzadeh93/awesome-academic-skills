# icer-experiments

Use when planning or auditing the methods and evidence in an ICER paper: soundness relative to claims, qualitative and quantitative standards, power, replication and the guidance reviewers receive on what not to criticise. Does not run anything or give ethics approval.

Venue: **ICER** (Computing education research).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/icer-experiments/` | `~/.claude/skills/icer-experiments/` |
| Codex | `.agents/skills/icer-experiments/` | `~/.agents/skills/icer-experiments/` |
| Antigravity | `.agents/skills/icer-experiments/` | `~/.gemini/config/skills/icer-experiments/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/icer/skills/icer-experiments ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/icer/skills/icer-experiments ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/icer/skills/icer-experiments ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://icer2026.acm.org/track/icer-2026-papers and to follow that page when they disagree.
