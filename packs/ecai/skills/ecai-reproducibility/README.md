# ecai-reproducibility

Use when making an ECAI paper reproducible: anonymous code and data for review, persistent archives after acceptance, no mutable web links, documented generative AI use, and what readers must receive. Does not certify results.

Venue: **ECAI** (Artificial intelligence).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/ecai-reproducibility/` | `~/.claude/skills/ecai-reproducibility/` |
| Codex | `.agents/skills/ecai-reproducibility/` | `~/.agents/skills/ecai-reproducibility/` |
| Antigravity | `.agents/skills/ecai-reproducibility/` | `~/.gemini/config/skills/ecai-reproducibility/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/ecai/skills/ecai-reproducibility ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/ecai/skills/ecai-reproducibility ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/ecai/skills/ecai-reproducibility ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://ecai2027.org/calls/main-track.html and to follow that page when they disagree.
