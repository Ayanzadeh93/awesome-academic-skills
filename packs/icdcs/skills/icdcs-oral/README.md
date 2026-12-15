# icdcs-oral

Use when preparing an ICDCS talk: an in-person conference where at least one original author presents each accepted paper, with a visa-based substitution request that is not guaranteed. The call states no talk length; the 2026 program used 22-minute slots. Does not set the slot.

Venue: **ICDCS** (Distributed computing).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/icdcs-oral/` | `~/.claude/skills/icdcs-oral/` |
| Codex | `.agents/skills/icdcs-oral/` | `~/.agents/skills/icdcs-oral/` |
| Antigravity | `.agents/skills/icdcs-oral/` | `~/.gemini/config/skills/icdcs-oral/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/icdcs/skills/icdcs-oral ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/icdcs/skills/icdcs-oral ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/icdcs/skills/icdcs-oral ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://icdcs2026.icdcs.org/calls/call-for-papers/ and to follow that page when they disagree.
