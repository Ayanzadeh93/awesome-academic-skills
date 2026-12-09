# aied-writing-style

Use when writing or tightening an AIED paper in Springer LNAI format: 14 pages for full papers or 8 for short papers, references included, an area of interest chosen, and a double-masked draft with ethics woven in. Does not check the template.

Venue: **AIED** (Artificial intelligence in education).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/aied-writing-style/` | `~/.claude/skills/aied-writing-style/` |
| Codex | `.agents/skills/aied-writing-style/` | `~/.agents/skills/aied-writing-style/` |
| Antigravity | `.agents/skills/aied-writing-style/` | `~/.gemini/config/skills/aied-writing-style/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/aied/skills/aied-writing-style ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/aied/skills/aied-writing-style ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/aied/skills/aied-writing-style ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://aied-conference.com/2027/call-for-papers/main-track and to follow that page when they disagree.
