# icsa-workflow

Use when scheduling an ICSA 2027 submission: the 30 October abstract, the 4 November paper deadline, 15 December notification, 11 January camera-ready, and the artifact track that follows. Assigns owners and dates. Does not write sections.

Venue: **ICSA** (Software architecture).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/icsa-workflow/` | `~/.claude/skills/icsa-workflow/` |
| Codex | `.agents/skills/icsa-workflow/` | `~/.agents/skills/icsa-workflow/` |
| Antigravity | `.agents/skills/icsa-workflow/` | `~/.gemini/config/skills/icsa-workflow/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/icsa/skills/icsa-workflow ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/icsa/skills/icsa-workflow ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/icsa/skills/icsa-workflow ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://conf.researchr.org/track/icsa-2027/icsa-2027-papers and to follow that page when they disagree.
