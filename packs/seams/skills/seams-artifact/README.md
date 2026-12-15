# seams-artifact

Use when planning an artifact for SEAMS: the separate artifact track with badges, what the research call states and what it leaves to the artifact page, plus the archive and README basics for adaptive systems. Does not state badge names or dates, which this call text did not give.

Venue: **SEAMS** (Self-adaptive and self-managing systems).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/seams-artifact/` | `~/.claude/skills/seams-artifact/` |
| Codex | `.agents/skills/seams-artifact/` | `~/.agents/skills/seams-artifact/` |
| Antigravity | `.agents/skills/seams-artifact/` | `~/.gemini/config/skills/seams-artifact/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/seams/skills/seams-artifact ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/seams/skills/seams-artifact ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/seams/skills/seams-artifact ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://conf.researchr.org/track/seams-2027/seams-2027-research-track and to follow that page when they disagree.
