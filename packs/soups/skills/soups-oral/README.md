# soups-oral

Use when preparing a SOUPS paper talk: 15 minutes in total with a recommended 12 for the talk and 3 for questions, 16:9 slides saved locally, no laptop provided, one designated presenter and the separate 5-minute lightning talks. Does not write the talk.

Venue: **SOUPS** (Usable privacy and security).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/soups-oral/` | `~/.claude/skills/soups-oral/` |
| Codex | `.agents/skills/soups-oral/` | `~/.agents/skills/soups-oral/` |
| Antigravity | `.agents/skills/soups-oral/` | `~/.gemini/config/skills/soups-oral/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/soups/skills/soups-oral ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/soups/skills/soups-oral ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/soups/skills/soups-oral ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://www.usenix.org/conference/soups2025/call-for-papers and to follow that page when they disagree.
