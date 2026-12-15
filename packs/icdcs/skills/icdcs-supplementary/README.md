# icdcs-supplementary

Use when deciding what goes beyond ICDCS's eleven pages: the limit includes figures, tables, appendices and references, and the call describes no separate supplementary upload. Says where each kind of content goes. Does not trim the paper.

Venue: **ICDCS** (Distributed computing).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/icdcs-supplementary/` | `~/.claude/skills/icdcs-supplementary/` |
| Codex | `.agents/skills/icdcs-supplementary/` | `~/.agents/skills/icdcs-supplementary/` |
| Antigravity | `.agents/skills/icdcs-supplementary/` | `~/.gemini/config/skills/icdcs-supplementary/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/icdcs/skills/icdcs-supplementary ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/icdcs/skills/icdcs-supplementary ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/icdcs/skills/icdcs-supplementary ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://icdcs2026.icdcs.org/calls/call-for-papers/ and to follow that page when they disagree.
