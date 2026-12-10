# aied-topic-selection

Use when judging whether a paper belongs at AIED and in which area of interest (technical, human or societal), and whether full paper, short paper, a sub-track, or a venue such as LAK, EDM, ITS, L@S or CHI fits better. Does not draft the paper.

Venue: **AIED** (Artificial intelligence in education).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/aied-topic-selection/` | `~/.claude/skills/aied-topic-selection/` |
| Codex | `.agents/skills/aied-topic-selection/` | `~/.agents/skills/aied-topic-selection/` |
| Antigravity | `.agents/skills/aied-topic-selection/` | `~/.gemini/config/skills/aied-topic-selection/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/aied/skills/aied-topic-selection ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/aied/skills/aied-topic-selection ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/aied/skills/aied-topic-selection ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://aied-conference.com/2027/call-for-papers/main-track and to follow that page when they disagree.
