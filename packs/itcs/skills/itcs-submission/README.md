# itcs-submission

Use when auditing the final ITCS PDF: at least 11 point, single column, no names, affiliations or emails, proofs of all central claims, a merits section in the first 10 pages, a COI declaration and any AI Disclosure at the end. Reports blockers. Does not edit the paper.

Venue: **ITCS** (Theoretical computer science).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/itcs-submission/` | `~/.claude/skills/itcs-submission/` |
| Codex | `.agents/skills/itcs-submission/` | `~/.agents/skills/itcs-submission/` |
| Antigravity | `.agents/skills/itcs-submission/` | `~/.gemini/config/skills/itcs-submission/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/itcs/skills/itcs-submission ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/itcs/skills/itcs-submission ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/itcs/skills/itcs-submission ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://itcs-conf.org/ and to follow that page when they disagree.
