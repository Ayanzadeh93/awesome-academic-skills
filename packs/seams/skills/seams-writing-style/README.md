# seams-writing-style

Use when writing or tightening a SEAMS paper in the IEEE conference format: full, short or industry length, an explicit adaptation loop, lightweight double-anonymous prose, and the GenAI and reference rules. Does not check the template.

Venue: **SEAMS** (Self-adaptive and self-managing systems).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/seams-writing-style/` | `~/.claude/skills/seams-writing-style/` |
| Codex | `.agents/skills/seams-writing-style/` | `~/.agents/skills/seams-writing-style/` |
| Antigravity | `.agents/skills/seams-writing-style/` | `~/.gemini/config/skills/seams-writing-style/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/seams/skills/seams-writing-style ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/seams/skills/seams-writing-style ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/seams/skills/seams-writing-style ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://conf.researchr.org/track/seams-2027/seams-2027-research-track and to follow that page when they disagree.
