# dsn-oral

Use when preparing a DSN talk: the in-person presentation expectation, dedicated sessions for Industry Track papers, the Best Paper Session and the audience vote for the Distinguished Best Paper Award. The call states no talk length. Does not set the slot.

Venue: **DSN** (Dependable and secure systems).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/dsn-oral/` | `~/.claude/skills/dsn-oral/` |
| Codex | `.agents/skills/dsn-oral/` | `~/.agents/skills/dsn-oral/` |
| Antigravity | `.agents/skills/dsn-oral/` | `~/.gemini/config/skills/dsn-oral/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/dsn/skills/dsn-oral ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/dsn/skills/dsn-oral ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/dsn/skills/dsn-oral ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://dsn2027-berlin.github.io/call-for-contributions/ and to follow that page when they disagree.
