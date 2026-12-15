# icst-topic-selection

Use when judging whether a paper belongs at ICST, the IEEE software testing, verification and validation conference, and whether the research track, industry, new ideas, registered reports or journal-first fits; or whether ICSE, FSE, ISSTA or a journal is better. Does not draft the paper.

Venue: **ICST** (Software testing, verification and validation).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/icst-topic-selection/` | `~/.claude/skills/icst-topic-selection/` |
| Codex | `.agents/skills/icst-topic-selection/` | `~/.agents/skills/icst-topic-selection/` |
| Antigravity | `.agents/skills/icst-topic-selection/` | `~/.gemini/config/skills/icst-topic-selection/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/icst/skills/icst-topic-selection ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/icst/skills/icst-topic-selection ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/icst/skills/icst-topic-selection ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://conf.researchr.org/track/icst-2027/icst-2027-research-papers and to follow that page when they disagree.
