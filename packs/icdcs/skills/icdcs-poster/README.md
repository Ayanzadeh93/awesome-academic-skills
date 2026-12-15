# icdcs-poster

Use when preparing an ICDCS poster or demo: a four-page paper at 11pt submitted to a separate poster and demonstration call, with its own April deadline, an author who must present, and up to one best poster and one best demo award. Does not design the poster.

Venue: **ICDCS** (Distributed computing).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/icdcs-poster/` | `~/.claude/skills/icdcs-poster/` |
| Codex | `.agents/skills/icdcs-poster/` | `~/.agents/skills/icdcs-poster/` |
| Antigravity | `.agents/skills/icdcs-poster/` | `~/.gemini/config/skills/icdcs-poster/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/icdcs/skills/icdcs-poster ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/icdcs/skills/icdcs-poster ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/icdcs/skills/icdcs-poster ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://icdcs2026.icdcs.org/calls/call-for-papers/ and to follow that page when they disagree.
