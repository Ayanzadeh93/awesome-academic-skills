# disc-poster

Use when a DISC programme asks for a poster. The 2026 call describes no poster session or poster track, so this gives a one-page layout for a distributed-computing result as advice and tells you to follow the organizers. Does not state a poster size.

Venue: **DISC** (Distributed computing).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/disc-poster/` | `~/.claude/skills/disc-poster/` |
| Codex | `.agents/skills/disc-poster/` | `~/.agents/skills/disc-poster/` |
| Antigravity | `.agents/skills/disc-poster/` | `~/.gemini/config/skills/disc-poster/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/disc/skills/disc-poster ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/disc/skills/disc-poster ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/disc/skills/disc-poster ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://www.disc-conference.org/wp/disc2026/call-for-papers/ and to follow that page when they disagree.
