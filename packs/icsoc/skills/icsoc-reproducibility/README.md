# icsoc-reproducibility

Use when making an ICSOC paper reproducible: the Artifact Availability and Reproducibility Statement at submission, public sharing of data and code, the anonymous repository link and the later Artifact Evaluation track with Open and Verified Artifacts recognition. Does not run the artifact.

Venue: **ICSOC** (Service-oriented computing).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/icsoc-reproducibility/` | `~/.claude/skills/icsoc-reproducibility/` |
| Codex | `.agents/skills/icsoc-reproducibility/` | `~/.agents/skills/icsoc-reproducibility/` |
| Antigravity | `.agents/skills/icsoc-reproducibility/` | `~/.gemini/config/skills/icsoc-reproducibility/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/icsoc/skills/icsoc-reproducibility ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/icsoc/skills/icsoc-reproducibility ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/icsoc/skills/icsoc-reproducibility ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://icsoc2026.it.p.lodz.pl/call-research-papers.html and to follow that page when they disagree.
