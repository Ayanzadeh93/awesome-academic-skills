# disc-workflow

Use when planning a DISC submission cycle with the 2026 dates as a template: registration 27 May, submission 1 June, rebuttal 21-25 July, notification 5 August, camera-ready 19 August. Builds a backward plan. Does not state next edition's dates.

Venue: **DISC** (Distributed computing).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/disc-workflow/` | `~/.claude/skills/disc-workflow/` |
| Codex | `.agents/skills/disc-workflow/` | `~/.agents/skills/disc-workflow/` |
| Antigravity | `.agents/skills/disc-workflow/` | `~/.gemini/config/skills/disc-workflow/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/disc/skills/disc-workflow ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/disc/skills/disc-workflow ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/disc/skills/disc-workflow ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://www.disc-conference.org/wp/disc2026/call-for-papers/ and to follow that page when they disagree.
