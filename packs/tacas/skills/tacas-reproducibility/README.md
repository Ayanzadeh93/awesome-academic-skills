# tacas-reproducibility

Use when making a TACAS result reproducible: the mandatory data availability statement, a pinned environment, version-pinned dependencies, a representative subset that runs in about 8 hours on a notebook, and the evidence an artifact evaluator will look for. Does not guarantee a badge.

Venue: **TACAS** (Verification and analysis tools).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/tacas-reproducibility/` | `~/.claude/skills/tacas-reproducibility/` |
| Codex | `.agents/skills/tacas-reproducibility/` | `~/.agents/skills/tacas-reproducibility/` |
| Antigravity | `.agents/skills/tacas-reproducibility/` | `~/.gemini/config/skills/tacas-reproducibility/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/tacas/skills/tacas-reproducibility ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/tacas/skills/tacas-reproducibility ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/tacas/skills/tacas-reproducibility ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://etaps.org/2027/conferences/tacas/ and to follow that page when they disagree.
