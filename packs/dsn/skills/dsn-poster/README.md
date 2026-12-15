# dsn-poster

Use when asked about posters at DSN: the 2027 call for contributions and the important-dates page describe no poster session, only the research, Industry, Disrupt, artifact and workshop tracks. This skill says what is not stated and where to ask. Does not invent a poster track.

Venue: **DSN** (Dependable and secure systems).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/dsn-poster/` | `~/.claude/skills/dsn-poster/` |
| Codex | `.agents/skills/dsn-poster/` | `~/.agents/skills/dsn-poster/` |
| Antigravity | `.agents/skills/dsn-poster/` | `~/.gemini/config/skills/dsn-poster/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/dsn/skills/dsn-poster ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/dsn/skills/dsn-poster ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/dsn/skills/dsn-poster ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://dsn2027-berlin.github.io/call-for-contributions/ and to follow that page when they disagree.
