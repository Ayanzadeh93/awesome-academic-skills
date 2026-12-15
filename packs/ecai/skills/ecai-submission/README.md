# ecai-submission

Use when auditing the final ECAI PDF and submission entry: 7 pages of body plus 2 for references and ethics, double-blind template, abstract and keywords, ORCIDs, quota, reciprocal reviewer and resubmission bundle. Reports blockers. Does not edit the paper.

Venue: **ECAI** (Artificial intelligence).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/ecai-submission/` | `~/.claude/skills/ecai-submission/` |
| Codex | `.agents/skills/ecai-submission/` | `~/.agents/skills/ecai-submission/` |
| Antigravity | `.agents/skills/ecai-submission/` | `~/.gemini/config/skills/ecai-submission/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/ecai/skills/ecai-submission ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/ecai/skills/ecai-submission ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/ecai/skills/ecai-submission ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://ecai2027.org/calls/main-track.html and to follow that page when they disagree.
