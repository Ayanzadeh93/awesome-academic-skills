# disc-topic-selection

Use when deciding whether a result fits DISC, the International Symposium on Distributed Computing, and whether it should go in as a regular paper or a brief announcement. Based on the 2026 call. Does not judge whether the result is correct or new.

Venue: **DISC** (Distributed computing).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/disc-topic-selection/` | `~/.claude/skills/disc-topic-selection/` |
| Codex | `.agents/skills/disc-topic-selection/` | `~/.agents/skills/disc-topic-selection/` |
| Antigravity | `.agents/skills/disc-topic-selection/` | `~/.gemini/config/skills/disc-topic-selection/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/disc/skills/disc-topic-selection ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/disc/skills/disc-topic-selection ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/disc/skills/disc-topic-selection ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://www.disc-conference.org/wp/disc2026/call-for-papers/ and to follow that page when they disagree.
