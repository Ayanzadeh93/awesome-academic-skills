# icsoc-artifact

Use when preparing the ICSOC Artifact Evaluation paper for an accepted paper: an exactly 6-page LNCS paper titled "Artifact for ...", a Zenodo-style repository, instructions and licensing, Open Artifacts or Verified Artifacts recognition and the 2026 dates. Does not run the artifact.

Venue: **ICSOC** (Service-oriented computing).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/icsoc-artifact/` | `~/.claude/skills/icsoc-artifact/` |
| Codex | `.agents/skills/icsoc-artifact/` | `~/.agents/skills/icsoc-artifact/` |
| Antigravity | `.agents/skills/icsoc-artifact/` | `~/.gemini/config/skills/icsoc-artifact/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/icsoc/skills/icsoc-artifact ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/icsoc/skills/icsoc-artifact ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/icsoc/skills/icsoc-artifact ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://icsoc2026.it.p.lodz.pl/call-research-papers.html and to follow that page when they disagree.
