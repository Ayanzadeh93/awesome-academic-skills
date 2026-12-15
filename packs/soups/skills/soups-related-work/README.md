# soups-related-work

Use when positioning a SOUPS paper: citing prior usable-security work, the SoK bar of a new taxonomy or argument beyond a survey, the replication rules to state why, differences and comparison, and the overlap note for related submissions. Does not choose citations.

Venue: **SOUPS** (Usable privacy and security).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/soups-related-work/` | `~/.claude/skills/soups-related-work/` |
| Codex | `.agents/skills/soups-related-work/` | `~/.agents/skills/soups-related-work/` |
| Antigravity | `.agents/skills/soups-related-work/` | `~/.gemini/config/skills/soups-related-work/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/soups/skills/soups-related-work ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/soups/skills/soups-related-work ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/soups/skills/soups-related-work ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://www.usenix.org/conference/soups2025/call-for-papers and to follow that page when they disagree.
