# iswc-workflow

Use when planning an ISWC research-track submission backward: a mandatory abstract a week before the paper, a rebuttal before reviewer discussion, then notification and camera-ready in summer. The 2024 dates and the 2026 abstract and paper dates are listed. Does not set this year's dates.

Venue: **ISWC** (Semantic Web and knowledge graphs).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/iswc-workflow/` | `~/.claude/skills/iswc-workflow/` |
| Codex | `.agents/skills/iswc-workflow/` | `~/.agents/skills/iswc-workflow/` |
| Antigravity | `.agents/skills/iswc-workflow/` | `~/.gemini/config/skills/iswc-workflow/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/iswc/skills/iswc-workflow ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/iswc/skills/iswc-workflow ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/iswc/skills/iswc-workflow ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://iswc.umbc.edu/call-for-research-track-papers/ and to follow that page when they disagree.
