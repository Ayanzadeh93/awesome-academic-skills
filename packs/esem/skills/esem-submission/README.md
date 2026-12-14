# esem-submission

Use when auditing the final ESEM PDF and HotCRP entry: LIPIcs format, 17 main pages plus 3, a structured abstract, a Data Availability section after the Conclusion, and double-anonymous text and repositories. Reports blockers. Does not edit the paper.

Venue: **ESEM** (Empirical software engineering and measurement).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/esem-submission/` | `~/.claude/skills/esem-submission/` |
| Codex | `.agents/skills/esem-submission/` | `~/.agents/skills/esem-submission/` |
| Antigravity | `.agents/skills/esem-submission/` | `~/.gemini/config/skills/esem-submission/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/esem/skills/esem-submission ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/esem/skills/esem-submission ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/esem/skills/esem-submission ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://conf.researchr.org/track/eseiw-2026/eseiw-2026-esem---technical-track and to follow that page when they disagree.
