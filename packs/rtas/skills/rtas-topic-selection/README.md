# rtas-topic-selection

Use when deciding whether a result fits RTAS, the IEEE Real-Time and Embedded Technology and Applications Symposium, which of its two tracks to choose and whether the timing properties are explicit enough. Based on the 2027 call. Does not judge the result.

Venue: **RTAS** (Real-time and embedded systems).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/rtas-topic-selection/` | `~/.claude/skills/rtas-topic-selection/` |
| Codex | `.agents/skills/rtas-topic-selection/` | `~/.agents/skills/rtas-topic-selection/` |
| Antigravity | `.agents/skills/rtas-topic-selection/` | `~/.gemini/config/skills/rtas-topic-selection/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/rtas/skills/rtas-topic-selection ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/rtas/skills/rtas-topic-selection ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/rtas/skills/rtas-topic-selection ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://2027.rtas.org/cfp/ and to follow that page when they disagree.
