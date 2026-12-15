# rtas-related-work

Use when writing related work and checking prior publication for an RTAS paper: original work only, workshop extensions with a DOI needing at least 30 percent new technical material and disclosure, anonymity of self-citations, and positioning against timing-aware work. Does not search the literature.

Venue: **RTAS** (Real-time and embedded systems).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/rtas-related-work/` | `~/.claude/skills/rtas-related-work/` |
| Codex | `.agents/skills/rtas-related-work/` | `~/.agents/skills/rtas-related-work/` |
| Antigravity | `.agents/skills/rtas-related-work/` | `~/.gemini/config/skills/rtas-related-work/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/rtas/skills/rtas-related-work ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/rtas/skills/rtas-related-work ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/rtas/skills/rtas-related-work ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://2027.rtas.org/cfp/ and to follow that page when they disagree.
