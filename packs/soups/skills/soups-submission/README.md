# soups-submission

Use when auditing the final SOUPS PDF before upload: the SOUPS template, 12 pages excluding acknowledgments, bibliography and appendices, anonymous title page and metadata, mandatory registration, overlap note and SoK or Replication title prefixes. Reports blockers. Does not edit.

Venue: **SOUPS** (Usable privacy and security).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/soups-submission/` | `~/.claude/skills/soups-submission/` |
| Codex | `.agents/skills/soups-submission/` | `~/.agents/skills/soups-submission/` |
| Antigravity | `.agents/skills/soups-submission/` | `~/.gemini/config/skills/soups-submission/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/soups/skills/soups-submission ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/soups/skills/soups-submission ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/soups/skills/soups-submission ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://www.usenix.org/conference/soups2025/call-for-papers and to follow that page when they disagree.
