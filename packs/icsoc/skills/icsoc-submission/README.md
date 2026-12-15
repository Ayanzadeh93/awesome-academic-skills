# icsoc-submission

Use when auditing the final ICSOC PDF: Springer LNCS, 10 to 15 pages including references, double-blind with no identity in text, figures, photos or links, EasyChair submission, up to two focus areas and the reproducibility statement. Reports blockers. Does not edit the paper.

Venue: **ICSOC** (Service-oriented computing).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/icsoc-submission/` | `~/.claude/skills/icsoc-submission/` |
| Codex | `.agents/skills/icsoc-submission/` | `~/.agents/skills/icsoc-submission/` |
| Antigravity | `.agents/skills/icsoc-submission/` | `~/.gemini/config/skills/icsoc-submission/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/icsoc/skills/icsoc-submission ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/icsoc/skills/icsoc-submission ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/icsoc/skills/icsoc-submission ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://icsoc2026.it.p.lodz.pl/call-research-papers.html and to follow that page when they disagree.
