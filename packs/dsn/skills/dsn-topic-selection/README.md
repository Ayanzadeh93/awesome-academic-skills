# dsn-topic-selection

Use when deciding whether work fits the DSN research track, the IEEE conference on Dependable Systems and Networks, and which paper category to submit: regular, practical experience report or tool description. Based on the 2027 call. Does not judge correctness.

Venue: **DSN** (Dependable and secure systems).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/dsn-topic-selection/` | `~/.claude/skills/dsn-topic-selection/` |
| Codex | `.agents/skills/dsn-topic-selection/` | `~/.agents/skills/dsn-topic-selection/` |
| Antigravity | `.agents/skills/dsn-topic-selection/` | `~/.gemini/config/skills/dsn-topic-selection/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/dsn/skills/dsn-topic-selection ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/dsn/skills/dsn-topic-selection ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/dsn/skills/dsn-topic-selection ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://dsn2027-berlin.github.io/call-for-contributions/ and to follow that page when they disagree.
