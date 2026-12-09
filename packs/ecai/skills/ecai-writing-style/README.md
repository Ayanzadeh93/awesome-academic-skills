# ecai-writing-style

Use when writing or tightening an ECAI paper in 7 pages of main text plus 2 for references: a 100 to 300 word abstract that drives reviewer assignment, claims for a broad AI audience, and anonymous prose. Does not check the template.

Venue: **ECAI** (Artificial intelligence).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/ecai-writing-style/` | `~/.claude/skills/ecai-writing-style/` |
| Codex | `.agents/skills/ecai-writing-style/` | `~/.agents/skills/ecai-writing-style/` |
| Antigravity | `.agents/skills/ecai-writing-style/` | `~/.gemini/config/skills/ecai-writing-style/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/ecai/skills/ecai-writing-style ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/ecai/skills/ecai-writing-style ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/ecai/skills/ecai-writing-style ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://ecai2027.org/calls/main-track.html and to follow that page when they disagree.
