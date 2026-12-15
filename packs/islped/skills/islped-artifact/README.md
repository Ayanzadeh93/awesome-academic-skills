# islped-artifact

Use when asked about artifact evaluation at ISLPED: the 2026 call describes none for papers, and the nearest route for a working design is the Low Power Design Contest with a 2-page demo abstract and a mandatory live demo. This skill says what is and is not stated. Does not invent a process.

Venue: **ISLPED** (Low power electronics and design).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/islped-artifact/` | `~/.claude/skills/islped-artifact/` |
| Codex | `.agents/skills/islped-artifact/` | `~/.agents/skills/islped-artifact/` |
| Antigravity | `.agents/skills/islped-artifact/` | `~/.gemini/config/skills/islped-artifact/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/islped/skills/islped-artifact ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/islped/skills/islped-artifact ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/islped/skills/islped-artifact ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://islped.org/2026/call-for-papers/ and to follow that page when they disagree.
