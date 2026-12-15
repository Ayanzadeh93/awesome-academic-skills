# cgo-related-work

Use when writing or auditing the related work of a CGO paper, comparing with existing compilers, tools and published techniques, treating tool papers' novelty-or-better-solution test and citing your own work without revealing identity. Does not claim a complete survey.

Venue: **CGO** (Code generation and optimization).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/cgo-related-work/` | `~/.claude/skills/cgo-related-work/` |
| Codex | `.agents/skills/cgo-related-work/` | `~/.agents/skills/cgo-related-work/` |
| Antigravity | `.agents/skills/cgo-related-work/` | `~/.gemini/config/skills/cgo-related-work/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/cgo/skills/cgo-related-work ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/cgo/skills/cgo-related-work ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/cgo/skills/cgo-related-work ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://2027.cgo.org/track/cgo-2027-papers and to follow that page when they disagree.
