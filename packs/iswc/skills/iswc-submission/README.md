# iswc-submission

Use when auditing the final ISWC PDF: dual anonymous format with no authors on page one, anonymized file name and properties, 15 pages excluding references in LNCS, a Supplemental Material Statement, and an abstract registered first. Reports blockers before desk rejection. These are the 2024 rules. Does not edit.

Venue: **ISWC** (Semantic Web and knowledge graphs).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/iswc-submission/` | `~/.claude/skills/iswc-submission/` |
| Codex | `.agents/skills/iswc-submission/` | `~/.agents/skills/iswc-submission/` |
| Antigravity | `.agents/skills/iswc-submission/` | `~/.gemini/config/skills/iswc-submission/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/iswc/skills/iswc-submission ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/iswc/skills/iswc-submission ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/iswc/skills/iswc-submission ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://iswc.umbc.edu/call-for-research-track-papers/ and to follow that page when they disagree.
