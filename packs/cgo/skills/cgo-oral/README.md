# cgo-oral

Use when preparing a CGO 2027 talk: in-person presentation is encouraged and remote presentation is allowed for authors who cannot travel for reasons beyond their control, in a joint HPCA, PPoPP, CC and CGO audience. Does not state a talk length, which the pages read do not give.

Venue: **CGO** (Code generation and optimization).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/cgo-oral/` | `~/.claude/skills/cgo-oral/` |
| Codex | `.agents/skills/cgo-oral/` | `~/.agents/skills/cgo-oral/` |
| Antigravity | `.agents/skills/cgo-oral/` | `~/.gemini/config/skills/cgo-oral/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/cgo/skills/cgo-oral ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/cgo/skills/cgo-oral ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/cgo/skills/cgo-oral ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://2027.cgo.org/track/cgo-2027-papers and to follow that page when they disagree.
