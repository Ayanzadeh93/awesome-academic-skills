# cgo-supplementary

Use when deciding what goes in the 11-page CGO paper and what goes in anonymised supplementary material uploaded at submission. The call says reviewers are not required to read either. Notes an inconsistency in how the call describes appendices. Does not allow content outside the supplementary file.

Venue: **CGO** (Code generation and optimization).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/cgo-supplementary/` | `~/.claude/skills/cgo-supplementary/` |
| Codex | `.agents/skills/cgo-supplementary/` | `~/.agents/skills/cgo-supplementary/` |
| Antigravity | `.agents/skills/cgo-supplementary/` | `~/.gemini/config/skills/cgo-supplementary/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/cgo/skills/cgo-supplementary ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/cgo/skills/cgo-supplementary ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/cgo/skills/cgo-supplementary ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://2027.cgo.org/track/cgo-2027-papers and to follow that page when they disagree.
