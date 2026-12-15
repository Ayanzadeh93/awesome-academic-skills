# icdcs-submission

Use when auditing the final ICDCS PDF: eleven pages including references and appendices, U.S. Letter, IEEE two-column 10pt, double-blind anonymization, and desk rejection for overlong or small-font papers. Reports blockers. Does not edit.

Venue: **ICDCS** (Distributed computing).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/icdcs-submission/` | `~/.claude/skills/icdcs-submission/` |
| Codex | `.agents/skills/icdcs-submission/` | `~/.agents/skills/icdcs-submission/` |
| Antigravity | `.agents/skills/icdcs-submission/` | `~/.gemini/config/skills/icdcs-submission/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/icdcs/skills/icdcs-submission ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/icdcs/skills/icdcs-submission ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/icdcs/skills/icdcs-submission ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://icdcs2026.icdcs.org/calls/call-for-papers/ and to follow that page when they disagree.
