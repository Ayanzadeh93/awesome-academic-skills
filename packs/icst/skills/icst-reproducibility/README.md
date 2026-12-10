# icst-reproducibility

Use when making an ICST paper reproducible: the anonymised replication package the 2027 call expects at submission, explaining its absence, archival after acceptance, and recording generative AI use. Does not certify results or award badges.

Venue: **ICST** (Software testing, verification and validation).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/icst-reproducibility/` | `~/.claude/skills/icst-reproducibility/` |
| Codex | `.agents/skills/icst-reproducibility/` | `~/.agents/skills/icst-reproducibility/` |
| Antigravity | `.agents/skills/icst-reproducibility/` | `~/.gemini/config/skills/icst-reproducibility/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/icst/skills/icst-reproducibility ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/icst/skills/icst-reproducibility ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/icst/skills/icst-reproducibility ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://conf.researchr.org/track/icst-2027/icst-2027-research-papers and to follow that page when they disagree.
