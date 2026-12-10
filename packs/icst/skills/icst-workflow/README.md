# icst-workflow

Use when scheduling an ICST 2027 submission: the 2 November paper deadline, the new initial notification of accept, major revision or reject, a five-week revision window, camera-ready and in-person presentation. Assigns owners and dates. Does not write sections.

Venue: **ICST** (Software testing, verification and validation).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/icst-workflow/` | `~/.claude/skills/icst-workflow/` |
| Codex | `.agents/skills/icst-workflow/` | `~/.agents/skills/icst-workflow/` |
| Antigravity | `.agents/skills/icst-workflow/` | `~/.gemini/config/skills/icst-workflow/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/icst/skills/icst-workflow ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/icst/skills/icst-workflow ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/icst/skills/icst-workflow ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://conf.researchr.org/track/icst-2027/icst-2027-research-papers and to follow that page when they disagree.
