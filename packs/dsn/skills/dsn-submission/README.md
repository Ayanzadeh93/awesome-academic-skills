# dsn-submission

Use when auditing the final DSN PDF: IEEE two-column 10-point format, page limit by category with references excluded, a first page with title, paper type and a 150-word abstract, embedded fonts, anonymity and file size. Reports blockers. Does not edit the paper.

Venue: **DSN** (Dependable and secure systems).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/dsn-submission/` | `~/.claude/skills/dsn-submission/` |
| Codex | `.agents/skills/dsn-submission/` | `~/.agents/skills/dsn-submission/` |
| Antigravity | `.agents/skills/dsn-submission/` | `~/.gemini/config/skills/dsn-submission/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/dsn/skills/dsn-submission ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/dsn/skills/dsn-submission ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/dsn/skills/dsn-submission ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://dsn2027-berlin.github.io/call-for-contributions/ and to follow that page when they disagree.
