# cgo-poster

Use when designing a poster for CGO 2027, whose site lists a Student Research Competition and workshops, for a code generation or optimization result. One claim, a code or IR picture and a spoken tour. The papers call describes no poster track. Does not assume a board size.

Venue: **CGO** (Code generation and optimization).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/cgo-poster/` | `~/.claude/skills/cgo-poster/` |
| Codex | `.agents/skills/cgo-poster/` | `~/.agents/skills/cgo-poster/` |
| Antigravity | `.agents/skills/cgo-poster/` | `~/.gemini/config/skills/cgo-poster/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/cgo/skills/cgo-poster ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/cgo/skills/cgo-poster ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/cgo/skills/cgo-poster ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://2027.cgo.org/track/cgo-2027-papers and to follow that page when they disagree.
