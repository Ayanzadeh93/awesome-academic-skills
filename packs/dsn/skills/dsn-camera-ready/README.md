# dsn-camera-ready

Use when preparing an accepted DSN paper: the shepherd's approval, the 12 or 8 page final limit, the AI Tool Usage section, IEEE publication, the 24 April 2027 deadline and the in-person presenter. The call gives no detailed camera-ready procedure. Does not state one.

Venue: **DSN** (Dependable and secure systems).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/dsn-camera-ready/` | `~/.claude/skills/dsn-camera-ready/` |
| Codex | `.agents/skills/dsn-camera-ready/` | `~/.agents/skills/dsn-camera-ready/` |
| Antigravity | `.agents/skills/dsn-camera-ready/` | `~/.gemini/config/skills/dsn-camera-ready/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/dsn/skills/dsn-camera-ready ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/dsn/skills/dsn-camera-ready ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/dsn/skills/dsn-camera-ready ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://dsn2027-berlin.github.io/call-for-contributions/ and to follow that page when they disagree.
