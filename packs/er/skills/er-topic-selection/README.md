# er-topic-selection

Use when deciding whether work fits ER, the conceptual modeling conference, and whether it is a full paper, a short paper or belongs in the posters and demos, doctoral, tutorial, panel or workshop tracks. Based on the 2026 call and its theme, conceptual modeling and sustainability. Does not judge correctness.

Venue: **ER** (Conceptual modeling).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/er-topic-selection/` | `~/.claude/skills/er-topic-selection/` |
| Codex | `.agents/skills/er-topic-selection/` | `~/.agents/skills/er-topic-selection/` |
| Antigravity | `.agents/skills/er-topic-selection/` | `~/.gemini/config/skills/er-topic-selection/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/er/skills/er-topic-selection ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/er/skills/er-topic-selection ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/er/skills/er-topic-selection ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://er2026.org/cfp.html and to follow that page when they disagree.
