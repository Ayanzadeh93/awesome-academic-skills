# icer-workflow

Use when scheduling an ICER submission: the early February title-and-abstract and paper dates, conditional-accept week, TAPS final version, HotCRP, ethics declarations and ORCIDs. Uses the 2026 dates as the template. Does not write sections.

Venue: **ICER** (Computing education research).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/icer-workflow/` | `~/.claude/skills/icer-workflow/` |
| Codex | `.agents/skills/icer-workflow/` | `~/.agents/skills/icer-workflow/` |
| Antigravity | `.agents/skills/icer-workflow/` | `~/.gemini/config/skills/icer-workflow/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/icer/skills/icer-workflow ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/icer/skills/icer-workflow ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/icer/skills/icer-workflow ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://icer2026.acm.org/track/icer-2026-papers and to follow that page when they disagree.
