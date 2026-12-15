# cgo-author-response

Use when writing a CGO author rebuttal in R1 or R2, answering an invitation to revise, or handling the artifact clarification and response periods. Triage reviews, answer with evidence from the submission and avoid unallowed promises. Does not state a rebuttal length, which the call does not give.

Venue: **CGO** (Code generation and optimization).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/cgo-author-response/` | `~/.claude/skills/cgo-author-response/` |
| Codex | `.agents/skills/cgo-author-response/` | `~/.agents/skills/cgo-author-response/` |
| Antigravity | `.agents/skills/cgo-author-response/` | `~/.gemini/config/skills/cgo-author-response/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/cgo/skills/cgo-author-response ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/cgo/skills/cgo-author-response ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/cgo/skills/cgo-author-response ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://2027.cgo.org/track/cgo-2027-papers and to follow that page when they disagree.
