# soups-poster

Use when preparing a SOUPS poster: the 2025 call for a 2-page non-anonymous abstract plus a draft poster, the priority and regular deadlines, posters on recently published work, the ethics statement, and the requirement that an author presents. Does not design the poster.

Venue: **SOUPS** (Usable privacy and security).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/soups-poster/` | `~/.claude/skills/soups-poster/` |
| Codex | `.agents/skills/soups-poster/` | `~/.agents/skills/soups-poster/` |
| Antigravity | `.agents/skills/soups-poster/` | `~/.gemini/config/skills/soups-poster/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/soups/skills/soups-poster ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/soups/skills/soups-poster ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/soups/skills/soups-poster ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://www.usenix.org/conference/soups2025/call-for-papers and to follow that page when they disagree.
