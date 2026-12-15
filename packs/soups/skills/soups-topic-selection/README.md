# soups-topic-selection

Use when deciding whether a study fits SOUPS and which paper type to choose: the human-aspects scope rule, the 2025 topic list, SoK and Replication papers and the sibling posters, lightning talks and workshops. Reports fit. Does not rank ideas.

Venue: **SOUPS** (Usable privacy and security).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/soups-topic-selection/` | `~/.claude/skills/soups-topic-selection/` |
| Codex | `.agents/skills/soups-topic-selection/` | `~/.agents/skills/soups-topic-selection/` |
| Antigravity | `.agents/skills/soups-topic-selection/` | `~/.gemini/config/skills/soups-topic-selection/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/soups/skills/soups-topic-selection ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/soups/skills/soups-topic-selection ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/soups/skills/soups-topic-selection ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://www.usenix.org/conference/soups2025/call-for-papers and to follow that page when they disagree.
