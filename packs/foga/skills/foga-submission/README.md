# foga-submission

Use when auditing the final FOGA PDF: ACM sigconf two-column format, 12 pages including references, no names or affiliations, neutral prior-work citations and the separate Linklings account. Reports blockers. Does not edit.

Venue: **FOGA** (Evolutionary computation theory).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/foga-submission/` | `~/.claude/skills/foga-submission/` |
| Codex | `.agents/skills/foga-submission/` | `~/.agents/skills/foga-submission/` |
| Antigravity | `.agents/skills/foga-submission/` | `~/.gemini/config/skills/foga-submission/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/foga/skills/foga-submission ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/foga/skills/foga-submission ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/foga/skills/foga-submission ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://naco.liacs.nl/foga2025/submission and to follow that page when they disagree.
