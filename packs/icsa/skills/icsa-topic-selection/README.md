# icsa-topic-selection

Use when judging whether a paper belongs at ICSA, the IEEE International Conference on Software Architecture, against the 2027 theme and the technical papers track, and whether ICSE, FSE, ECSA or a journal fits better. Does not draft the paper.

Venue: **ICSA** (Software architecture).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/icsa-topic-selection/` | `~/.claude/skills/icsa-topic-selection/` |
| Codex | `.agents/skills/icsa-topic-selection/` | `~/.agents/skills/icsa-topic-selection/` |
| Antigravity | `.agents/skills/icsa-topic-selection/` | `~/.gemini/config/skills/icsa-topic-selection/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/icsa/skills/icsa-topic-selection ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/icsa/skills/icsa-topic-selection ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/icsa/skills/icsa-topic-selection ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://conf.researchr.org/track/icsa-2027/icsa-2027-papers and to follow that page when they disagree.
