# icer-topic-selection

Use when judging whether a paper belongs at ICER, the ACM computing education research conference, and whether the research track, lightning talks and posters, work in progress or the doctoral consortium fits; or whether SIGCSE TS, ITiCSE, Koli Calling or a journal is better. Does not draft the paper.

Venue: **ICER** (Computing education research).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/icer-topic-selection/` | `~/.claude/skills/icer-topic-selection/` |
| Codex | `.agents/skills/icer-topic-selection/` | `~/.agents/skills/icer-topic-selection/` |
| Antigravity | `.agents/skills/icer-topic-selection/` | `~/.gemini/config/skills/icer-topic-selection/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/icer/skills/icer-topic-selection ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/icer/skills/icer-topic-selection ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/icer/skills/icer-topic-selection ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://icer2026.acm.org/track/icer-2026-papers and to follow that page when they disagree.
