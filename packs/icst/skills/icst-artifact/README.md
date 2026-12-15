# icst-artifact

Use when preparing an artifact for the ICST 2027 Artifact Evaluation track, open only to authors of accepted research papers: IEEE Artifact Available and Artifact Reviewed badges, Docker or VM images, the archival repository, the README sections and the two-page abstract. Does not promise a badge.

Venue: **ICST** (Software testing, verification and validation).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/icst-artifact/` | `~/.claude/skills/icst-artifact/` |
| Codex | `.agents/skills/icst-artifact/` | `~/.agents/skills/icst-artifact/` |
| Antigravity | `.agents/skills/icst-artifact/` | `~/.gemini/config/skills/icst-artifact/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/icst/skills/icst-artifact ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/icst/skills/icst-artifact ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/icst/skills/icst-artifact ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://conf.researchr.org/track/icst-2027/icst-2027-research-papers and to follow that page when they disagree.
