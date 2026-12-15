# icws-submission

Use when auditing the final ICWS PDF: IEEE two-column US Letter, page range by paper type with references extra, five to eight keywords, anonymity with no identity in text, figures, photos or links, a single PDF and the EasyChair submission. Reports blockers. Does not edit the paper.

Venue: **ICWS** (Web and service computing).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/icws-submission/` | `~/.claude/skills/icws-submission/` |
| Codex | `.agents/skills/icws-submission/` | `~/.agents/skills/icws-submission/` |
| Antigravity | `.agents/skills/icws-submission/` | `~/.gemini/config/skills/icws-submission/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/icws/skills/icws-submission ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/icws/skills/icws-submission ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/icws/skills/icws-submission ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://services.conferences.computer.org/2026/icws/icws-call-for-papers/ and to follow that page when they disagree.
