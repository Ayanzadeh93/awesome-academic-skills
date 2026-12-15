# disc-artifact

Use when a DISC submission has software or data and you ask whether an artifact track exists. The 2026 call describes none, so this covers publishing code safely, the brief announcement for a software distribution and anonymity. Does not invent an evaluation badge.

Venue: **DISC** (Distributed computing).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/disc-artifact/` | `~/.claude/skills/disc-artifact/` |
| Codex | `.agents/skills/disc-artifact/` | `~/.agents/skills/disc-artifact/` |
| Antigravity | `.agents/skills/disc-artifact/` | `~/.gemini/config/skills/disc-artifact/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/disc/skills/disc-artifact ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/disc/skills/disc-artifact ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/disc/skills/disc-artifact ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://www.disc-conference.org/wp/disc2026/call-for-papers/ and to follow that page when they disagree.
