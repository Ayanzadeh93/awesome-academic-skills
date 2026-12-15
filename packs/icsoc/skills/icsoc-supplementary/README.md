# icsoc-supplementary

Use when deciding what extra material accompanies an ICSOC paper: an anonymous repository link that reviewers need not read, the 2-page revision appendix for early submissions and the page range that includes references. Does not trim the paper.

Venue: **ICSOC** (Service-oriented computing).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/icsoc-supplementary/` | `~/.claude/skills/icsoc-supplementary/` |
| Codex | `.agents/skills/icsoc-supplementary/` | `~/.agents/skills/icsoc-supplementary/` |
| Antigravity | `.agents/skills/icsoc-supplementary/` | `~/.gemini/config/skills/icsoc-supplementary/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/icsoc/skills/icsoc-supplementary ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/icsoc/skills/icsoc-supplementary ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/icsoc/skills/icsoc-supplementary ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://icsoc2026.it.p.lodz.pl/call-research-papers.html and to follow that page when they disagree.
