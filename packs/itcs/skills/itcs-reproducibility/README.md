# itcs-reproducibility

Use when making an ITCS paper verifiable: precise definitions, theorem statements with quantifiers, complete proofs of all central claims, the full version posted online before the conference, and any computation described. The page has no checklist. Does not check proofs.

Venue: **ITCS** (Theoretical computer science).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/itcs-reproducibility/` | `~/.claude/skills/itcs-reproducibility/` |
| Codex | `.agents/skills/itcs-reproducibility/` | `~/.agents/skills/itcs-reproducibility/` |
| Antigravity | `.agents/skills/itcs-reproducibility/` | `~/.gemini/config/skills/itcs-reproducibility/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/itcs/skills/itcs-reproducibility ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/itcs/skills/itcs-reproducibility ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/itcs/skills/itcs-reproducibility ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://itcs-conf.org/ and to follow that page when they disagree.
