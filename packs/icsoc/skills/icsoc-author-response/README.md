# icsoc-author-response

Use when responding to ICSOC early-round reviews: a minor or major revision decision means revising and resubmitting with an appendix of at most 2 pages describing how the reviewers' comments were addressed, and a rejection allows a substantially revised regular submission. No rebuttal text is described. Does not decide the outcome.

Venue: **ICSOC** (Service-oriented computing).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/icsoc-author-response/` | `~/.claude/skills/icsoc-author-response/` |
| Codex | `.agents/skills/icsoc-author-response/` | `~/.agents/skills/icsoc-author-response/` |
| Antigravity | `.agents/skills/icsoc-author-response/` | `~/.gemini/config/skills/icsoc-author-response/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/icsoc/skills/icsoc-author-response ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/icsoc/skills/icsoc-author-response ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/icsoc/skills/icsoc-author-response ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://icsoc2026.it.p.lodz.pl/call-research-papers.html and to follow that page when they disagree.
