# alenex-topic-selection

Use when deciding whether work fits ALENEX: the call wants design, implementation and experimental evaluation of algorithms and data structures, ideally bridging theory and practice, plus methodology papers on experimental standards. Reports fit against the topic list. Does not rank ideas.

Venue: **ALENEX** (Algorithm engineering).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/alenex-topic-selection/` | `~/.claude/skills/alenex-topic-selection/` |
| Codex | `.agents/skills/alenex-topic-selection/` | `~/.agents/skills/alenex-topic-selection/` |
| Antigravity | `.agents/skills/alenex-topic-selection/` | `~/.gemini/config/skills/alenex-topic-selection/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/alenex/skills/alenex-topic-selection ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/alenex/skills/alenex-topic-selection ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/alenex/skills/alenex-topic-selection ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://easychair.org/cfp/ALENEX26 and to follow that page when they disagree.
