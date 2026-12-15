# icws-topic-selection

Use when deciding whether work fits ICWS, the IEEE International Conference on Web Services, which of its 11 research themes to choose and whether it is a regular, short or work-in-progress paper. Based on the 2026 call. Does not judge correctness.

Venue: **ICWS** (Web and service computing).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/icws-topic-selection/` | `~/.claude/skills/icws-topic-selection/` |
| Codex | `.agents/skills/icws-topic-selection/` | `~/.agents/skills/icws-topic-selection/` |
| Antigravity | `.agents/skills/icws-topic-selection/` | `~/.gemini/config/skills/icws-topic-selection/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/icws/skills/icws-topic-selection ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/icws/skills/icws-topic-selection ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/icws/skills/icws-topic-selection ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://services.conferences.computer.org/2026/icws/icws-call-for-papers/ and to follow that page when they disagree.
