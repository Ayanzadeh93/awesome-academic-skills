# cgo-submission

Use when auditing the final CGO PDF and HotCRP entry: ACM SIGPLAN review and anonymous options, 11 pages excluding bibliography, line and page numbers, letter size, black-and-white readability, the Tool or Practical title prefix, ORCIDs and declared conflicts. Reports blockers. Does not edit the paper.

Venue: **CGO** (Code generation and optimization).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/cgo-submission/` | `~/.claude/skills/cgo-submission/` |
| Codex | `.agents/skills/cgo-submission/` | `~/.agents/skills/cgo-submission/` |
| Antigravity | `.agents/skills/cgo-submission/` | `~/.gemini/config/skills/cgo-submission/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/cgo/skills/cgo-submission ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/cgo/skills/cgo-submission ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/cgo/skills/cgo-submission ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://2027.cgo.org/track/cgo-2027-papers and to follow that page when they disagree.
