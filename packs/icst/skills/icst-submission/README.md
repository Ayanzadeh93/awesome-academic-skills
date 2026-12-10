# icst-submission

Use when auditing the final ICST PDF and HotCRP entry: IEEE two-column letter template, 10 pages including appendices plus 2 for references, double-blind text and artifacts, AI disclosure and the replication package. Reports blockers. Does not edit the paper.

Venue: **ICST** (Software testing, verification and validation).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/icst-submission/` | `~/.claude/skills/icst-submission/` |
| Codex | `.agents/skills/icst-submission/` | `~/.agents/skills/icst-submission/` |
| Antigravity | `.agents/skills/icst-submission/` | `~/.gemini/config/skills/icst-submission/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/icst/skills/icst-submission ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/icst/skills/icst-submission ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/icst/skills/icst-submission ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://conf.researchr.org/track/icst-2027/icst-2027-research-papers and to follow that page when they disagree.
