# itcs-supplementary

Use when deciding where long proofs and extra material go for ITCS: inside the submission with clear proofs of all central claims, a full version posted online, and the one-page abstract option in the proceedings. The page describes no separate supplement. Does not state one.

Venue: **ITCS** (Theoretical computer science).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/itcs-supplementary/` | `~/.claude/skills/itcs-supplementary/` |
| Codex | `.agents/skills/itcs-supplementary/` | `~/.agents/skills/itcs-supplementary/` |
| Antigravity | `.agents/skills/itcs-supplementary/` | `~/.gemini/config/skills/itcs-supplementary/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/itcs/skills/itcs-supplementary ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/itcs/skills/itcs-supplementary ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/itcs/skills/itcs-supplementary ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://itcs-conf.org/ and to follow that page when they disagree.
