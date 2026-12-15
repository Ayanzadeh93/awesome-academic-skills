# iswc-topic-selection

Use when deciding whether work fits ISWC and which track to send it to: Research, Resource or In-Use. Reports fit to the Semantic Web area, the explicit Semantic Web application statement and desk-rejection risk. These are the 2024 rules. Does not judge quality.

Venue: **ISWC** (Semantic Web and knowledge graphs).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/iswc-topic-selection/` | `~/.claude/skills/iswc-topic-selection/` |
| Codex | `.agents/skills/iswc-topic-selection/` | `~/.agents/skills/iswc-topic-selection/` |
| Antigravity | `.agents/skills/iswc-topic-selection/` | `~/.gemini/config/skills/iswc-topic-selection/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/iswc/skills/iswc-topic-selection ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/iswc/skills/iswc-topic-selection ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/iswc/skills/iswc-topic-selection ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://iswc.umbc.edu/call-for-research-track-papers/ and to follow that page when they disagree.
