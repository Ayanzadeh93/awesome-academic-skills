# dsn-writing-style

Use when writing or revising a DSN paper: a first page that carries the title, paper type and a 150-word abstract, a clear novel contribution, practical applicability and validity, and the criteria the committee uses. Does not rewrite the paper.

Venue: **DSN** (Dependable and secure systems).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/dsn-writing-style/` | `~/.claude/skills/dsn-writing-style/` |
| Codex | `.agents/skills/dsn-writing-style/` | `~/.agents/skills/dsn-writing-style/` |
| Antigravity | `.agents/skills/dsn-writing-style/` | `~/.gemini/config/skills/dsn-writing-style/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/dsn/skills/dsn-writing-style ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/dsn/skills/dsn-writing-style ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/dsn/skills/dsn-writing-style ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://dsn2027-berlin.github.io/call-for-contributions/ and to follow that page when they disagree.
