# itcs-related-work

Use when positioning an ITCS paper: significance and place within or outside the field's literature, no omitted or anonymized key references, arXiv ECCC and IACR posting, and the rules on prior, simultaneous and subsequent submissions. Based on the 2027 page. Does not search the literature.

Venue: **ITCS** (Theoretical computer science).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/itcs-related-work/` | `~/.claude/skills/itcs-related-work/` |
| Codex | `.agents/skills/itcs-related-work/` | `~/.agents/skills/itcs-related-work/` |
| Antigravity | `.agents/skills/itcs-related-work/` | `~/.gemini/config/skills/itcs-related-work/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/itcs/skills/itcs-related-work ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/itcs/skills/itcs-related-work ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/itcs/skills/itcs-related-work ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://itcs-conf.org/ and to follow that page when they disagree.
