# icdcs-topic-selection

Use when deciding whether work fits ICDCS, the IEEE International Conference on Distributed Computing Systems: twelve technical tracks from edge and mobile computing to distributed algorithms, blockchains, AI/ML-driven systems and real-time computing. Reports fit and track. Does not rank ideas.

Venue: **ICDCS** (Distributed computing).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/icdcs-topic-selection/` | `~/.claude/skills/icdcs-topic-selection/` |
| Codex | `.agents/skills/icdcs-topic-selection/` | `~/.agents/skills/icdcs-topic-selection/` |
| Antigravity | `.agents/skills/icdcs-topic-selection/` | `~/.gemini/config/skills/icdcs-topic-selection/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/icdcs/skills/icdcs-topic-selection ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/icdcs/skills/icdcs-topic-selection ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/icdcs/skills/icdcs-topic-selection ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://icdcs2026.icdcs.org/calls/call-for-papers/ and to follow that page when they disagree.
