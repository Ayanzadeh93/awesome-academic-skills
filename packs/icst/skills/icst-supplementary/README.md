# icst-supplementary

Use when deciding what material to supply beyond an ICST paper: appendices that count toward the 10 pages, an anonymised replication package, and what the call does not state about a separate supplementary file. Does not shorten the paper for you.

Venue: **ICST** (Software testing, verification and validation).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/icst-supplementary/` | `~/.claude/skills/icst-supplementary/` |
| Codex | `.agents/skills/icst-supplementary/` | `~/.agents/skills/icst-supplementary/` |
| Antigravity | `.agents/skills/icst-supplementary/` | `~/.gemini/config/skills/icst-supplementary/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/icst/skills/icst-supplementary ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/icst/skills/icst-supplementary ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/icst/skills/icst-supplementary ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://conf.researchr.org/track/icst-2027/icst-2027-research-papers and to follow that page when they disagree.
