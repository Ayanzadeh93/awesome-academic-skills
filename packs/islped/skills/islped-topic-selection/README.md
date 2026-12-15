# islped-topic-selection

Use when deciding whether work fits ISLPED, the ACM/IEEE International Symposium on Low Power Electronics and Design, and which of its tracks to choose: technology, circuits and architecture; EDA, systems and software; AI/ML, quantum and emerging hardware; or the industrial design track. Based on the 2026 call. Does not judge correctness.

Venue: **ISLPED** (Low power electronics and design).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/islped-topic-selection/` | `~/.claude/skills/islped-topic-selection/` |
| Codex | `.agents/skills/islped-topic-selection/` | `~/.agents/skills/islped-topic-selection/` |
| Antigravity | `.agents/skills/islped-topic-selection/` | `~/.gemini/config/skills/islped-topic-selection/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/islped/skills/islped-topic-selection ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/islped/skills/islped-topic-selection ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/islped/skills/islped-topic-selection ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://islped.org/2026/call-for-papers/ and to follow that page when they disagree.
