# esorics-topic-selection

Use when deciding whether work fits ESORICS: computer security and privacy across access control, privacy technologies, systems, network, software and hardware security, formal methods, usable security and AI security. Reports fit against the call's topic list. Does not rank ideas.

Venue: **ESORICS** (Computer security and privacy).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/esorics-topic-selection/` | `~/.claude/skills/esorics-topic-selection/` |
| Codex | `.agents/skills/esorics-topic-selection/` | `~/.agents/skills/esorics-topic-selection/` |
| Antigravity | `.agents/skills/esorics-topic-selection/` | `~/.gemini/config/skills/esorics-topic-selection/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/esorics/skills/esorics-topic-selection ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/esorics/skills/esorics-topic-selection ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/esorics/skills/esorics-topic-selection ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://easychair.org/cfp/ESORICS-2026 and to follow that page when they disagree.
