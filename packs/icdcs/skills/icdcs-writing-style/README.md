# icdcs-writing-style

Use when drafting an ICDCS paper: up to eleven pages including figures, tables, appendices and references, in the IEEE two-column format at 10pt, anonymous for double-blind review. The call gives no section or wording rules. Does not write the text.

Venue: **ICDCS** (Distributed computing).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/icdcs-writing-style/` | `~/.claude/skills/icdcs-writing-style/` |
| Codex | `.agents/skills/icdcs-writing-style/` | `~/.agents/skills/icdcs-writing-style/` |
| Antigravity | `.agents/skills/icdcs-writing-style/` | `~/.gemini/config/skills/icdcs-writing-style/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/icdcs/skills/icdcs-writing-style ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/icdcs/skills/icdcs-writing-style ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/icdcs/skills/icdcs-writing-style ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://icdcs2026.icdcs.org/calls/call-for-papers/ and to follow that page when they disagree.
