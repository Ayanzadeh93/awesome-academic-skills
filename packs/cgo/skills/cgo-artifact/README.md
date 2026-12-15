# cgo-artifact

Use when preparing a CGO 2027 artifact: the mandatory route for tool papers, the optional route for accepted papers, the two-page Artifact Appendix before the references, single-blind review, containers, badges and the clarification and author-response periods. Does not promise a badge.

Venue: **CGO** (Code generation and optimization).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/cgo-artifact/` | `~/.claude/skills/cgo-artifact/` |
| Codex | `.agents/skills/cgo-artifact/` | `~/.agents/skills/cgo-artifact/` |
| Antigravity | `.agents/skills/cgo-artifact/` | `~/.gemini/config/skills/cgo-artifact/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/cgo/skills/cgo-artifact ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/cgo/skills/cgo-artifact ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/cgo/skills/cgo-artifact ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://2027.cgo.org/track/cgo-2027-papers and to follow that page when they disagree.
