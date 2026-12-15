# cgo-workflow

Use when planning the CGO 2027 cycle across its two rounds, the possible outcomes of round one including an invitation to revise, and the artifact-evaluation dates. Builds a plan for each round. Does not state a camera-ready date, which the pages read do not give.

Venue: **CGO** (Code generation and optimization).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/cgo-workflow/` | `~/.claude/skills/cgo-workflow/` |
| Codex | `.agents/skills/cgo-workflow/` | `~/.agents/skills/cgo-workflow/` |
| Antigravity | `.agents/skills/cgo-workflow/` | `~/.gemini/config/skills/cgo-workflow/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/cgo/skills/cgo-workflow ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/cgo/skills/cgo-workflow ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/cgo/skills/cgo-workflow ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://2027.cgo.org/track/cgo-2027-papers and to follow that page when they disagree.
