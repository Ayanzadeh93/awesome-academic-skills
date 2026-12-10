# seams-related-work

Use when positioning a SEAMS paper against self-adaptive systems literature under lightweight double-anonymous review: preprints with a different title, concurrent submission, shared submission lists and fabricated references. Does not run the search.

Venue: **SEAMS** (Self-adaptive and self-managing systems).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/seams-related-work/` | `~/.claude/skills/seams-related-work/` |
| Codex | `.agents/skills/seams-related-work/` | `~/.agents/skills/seams-related-work/` |
| Antigravity | `.agents/skills/seams-related-work/` | `~/.gemini/config/skills/seams-related-work/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/seams/skills/seams-related-work ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/seams/skills/seams-related-work ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/seams/skills/seams-related-work ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://conf.researchr.org/track/seams-2027/seams-2027-research-track and to follow that page when they disagree.
