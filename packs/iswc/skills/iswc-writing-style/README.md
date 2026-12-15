# iswc-writing-style

Use when drafting an ISWC research paper: English, up to 15 pages excluding references in Springer LNCS style as PDF or HTML, clear claims and limits, a Supplemental Material Statement and metadata links. These are the 2024 rules. Does not write the text.

Venue: **ISWC** (Semantic Web and knowledge graphs).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/iswc-writing-style/` | `~/.claude/skills/iswc-writing-style/` |
| Codex | `.agents/skills/iswc-writing-style/` | `~/.agents/skills/iswc-writing-style/` |
| Antigravity | `.agents/skills/iswc-writing-style/` | `~/.gemini/config/skills/iswc-writing-style/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/iswc/skills/iswc-writing-style ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/iswc/skills/iswc-writing-style ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/iswc/skills/iswc-writing-style ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://iswc.umbc.edu/call-for-research-track-papers/ and to follow that page when they disagree.
