# rtas-submission

Use when auditing the final RTAS PDF: IEEEtran 10pt conference, 11 pages of technical content with only acknowledgments and references beyond, double-anonymous, AI disclosure in the Acknowledgments, ORCID for each author and the firm deadline. Reports blockers. Does not edit the paper.

Venue: **RTAS** (Real-time and embedded systems).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/rtas-submission/` | `~/.claude/skills/rtas-submission/` |
| Codex | `.agents/skills/rtas-submission/` | `~/.agents/skills/rtas-submission/` |
| Antigravity | `.agents/skills/rtas-submission/` | `~/.gemini/config/skills/rtas-submission/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/rtas/skills/rtas-submission ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/rtas/skills/rtas-submission ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/rtas/skills/rtas-submission ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://2027.rtas.org/cfp/ and to follow that page when they disagree.
