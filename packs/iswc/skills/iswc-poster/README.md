# iswc-poster

Use when asked about posters at ISWC: the research-track call describes no poster session or poster abstract, and other tracks have their own calls that were not readable. Says what is and is not stated. These are the 2024 rules. Does not invent a poster process.

Venue: **ISWC** (Semantic Web and knowledge graphs).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/iswc-poster/` | `~/.claude/skills/iswc-poster/` |
| Codex | `.agents/skills/iswc-poster/` | `~/.agents/skills/iswc-poster/` |
| Antigravity | `.agents/skills/iswc-poster/` | `~/.gemini/config/skills/iswc-poster/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/iswc/skills/iswc-poster ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/iswc/skills/iswc-poster ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/iswc/skills/iswc-poster ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://iswc.umbc.edu/call-for-research-track-papers/ and to follow that page when they disagree.
