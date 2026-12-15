# dsn-workflow

Use when planning a DSN research-track submission against the 2027 schedule: abstract, paper, early rejection, a rebuttal and revision window, notification, optional artifact, and camera-ready. Plans backwards from the dates. Does not write the paper.

Venue: **DSN** (Dependable and secure systems).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/dsn-workflow/` | `~/.claude/skills/dsn-workflow/` |
| Codex | `.agents/skills/dsn-workflow/` | `~/.agents/skills/dsn-workflow/` |
| Antigravity | `.agents/skills/dsn-workflow/` | `~/.gemini/config/skills/dsn-workflow/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/dsn/skills/dsn-workflow ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/dsn/skills/dsn-workflow ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/dsn/skills/dsn-workflow ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://dsn2027-berlin.github.io/call-for-contributions/ and to follow that page when they disagree.
