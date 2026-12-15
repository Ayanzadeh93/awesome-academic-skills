# icer-submission

Use when auditing the final ICER PDF and HotCRP entry: single-column anonymous ACM template, 18 pages excluding references, appendices before references, anonymisation, ethics checkboxes and the structured abstract. Reports blockers. Does not edit the paper.

Venue: **ICER** (Computing education research).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/icer-submission/` | `~/.claude/skills/icer-submission/` |
| Codex | `.agents/skills/icer-submission/` | `~/.agents/skills/icer-submission/` |
| Antigravity | `.agents/skills/icer-submission/` | `~/.gemini/config/skills/icer-submission/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/icer/skills/icer-submission ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/icer/skills/icer-submission ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/icer/skills/icer-submission ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://icer2026.acm.org/track/icer-2026-papers and to follow that page when they disagree.
