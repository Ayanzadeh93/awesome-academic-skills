# itcs-topic-selection

Use when deciding whether a theoretical computer science result fits ITCS, Innovations in Theoretical Computer Science, and how to frame its innovation: a new concept, model, technique, line of inquiry or surprising connection. Based on the 2027 page. Does not judge correctness.

Venue: **ITCS** (Theoretical computer science).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/itcs-topic-selection/` | `~/.claude/skills/itcs-topic-selection/` |
| Codex | `.agents/skills/itcs-topic-selection/` | `~/.agents/skills/itcs-topic-selection/` |
| Antigravity | `.agents/skills/itcs-topic-selection/` | `~/.gemini/config/skills/itcs-topic-selection/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/itcs/skills/itcs-topic-selection ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/itcs/skills/itcs-topic-selection ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/itcs/skills/itcs-topic-selection ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://itcs-conf.org/ and to follow that page when they disagree.
