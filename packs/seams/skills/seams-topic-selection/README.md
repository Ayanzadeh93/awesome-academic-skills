# seams-topic-selection

Use when judging whether a paper belongs at SEAMS, the ACM/IEEE Symposium on Software Engineering for Adaptive and Self-Managing Systems, and whether the full, short or industry paper type fits; or whether ICSE, FSE, ICAC or a journal is better. Does not draft the paper.

Venue: **SEAMS** (Self-adaptive and self-managing systems).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/seams-topic-selection/` | `~/.claude/skills/seams-topic-selection/` |
| Codex | `.agents/skills/seams-topic-selection/` | `~/.agents/skills/seams-topic-selection/` |
| Antigravity | `.agents/skills/seams-topic-selection/` | `~/.gemini/config/skills/seams-topic-selection/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/seams/skills/seams-topic-selection ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/seams/skills/seams-topic-selection ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/seams/skills/seams-topic-selection ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://conf.researchr.org/track/seams-2027/seams-2027-research-track and to follow that page when they disagree.
