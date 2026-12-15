# icdcs-related-work

Use when positioning an ICDCS paper: original and unpublished work that is not under concurrent submission, double-blind treatment of your own prior work, and preprints allowed but discouraged with a different title and abstract. Does not choose citations.

Venue: **ICDCS** (Distributed computing).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/icdcs-related-work/` | `~/.claude/skills/icdcs-related-work/` |
| Codex | `.agents/skills/icdcs-related-work/` | `~/.agents/skills/icdcs-related-work/` |
| Antigravity | `.agents/skills/icdcs-related-work/` | `~/.gemini/config/skills/icdcs-related-work/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/icdcs/skills/icdcs-related-work ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/icdcs/skills/icdcs-related-work ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/icdcs/skills/icdcs-related-work ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://icdcs2026.icdcs.org/calls/call-for-papers/ and to follow that page when they disagree.
