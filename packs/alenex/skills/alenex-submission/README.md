# alenex-submission

Use when auditing the final ALENEX PDF: the double-column macro, 10 pages excluding front matter, references and a marked appendix, no author names or affiliations, third-person self-citation, anonymous links, journal status on the front page and the EasyChair upload. Reports blockers. Does not edit.

Venue: **ALENEX** (Algorithm engineering).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/alenex-submission/` | `~/.claude/skills/alenex-submission/` |
| Codex | `.agents/skills/alenex-submission/` | `~/.agents/skills/alenex-submission/` |
| Antigravity | `.agents/skills/alenex-submission/` | `~/.gemini/config/skills/alenex-submission/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/alenex/skills/alenex-submission ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/alenex/skills/alenex-submission ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/alenex/skills/alenex-submission ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://easychair.org/cfp/ALENEX26 and to follow that page when they disagree.
