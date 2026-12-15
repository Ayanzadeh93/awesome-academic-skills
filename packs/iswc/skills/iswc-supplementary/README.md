# iswc-supplementary

Use when preparing ISWC supplemental material: a zip uploaded to EasyChair within a 100 MB total or an anonymized repository link, with a main paper that must stand on its own and reviewers not obliged to read the supplement. These are the 2024 rules. Does not trim the paper.

Venue: **ISWC** (Semantic Web and knowledge graphs).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/iswc-supplementary/` | `~/.claude/skills/iswc-supplementary/` |
| Codex | `.agents/skills/iswc-supplementary/` | `~/.agents/skills/iswc-supplementary/` |
| Antigravity | `.agents/skills/iswc-supplementary/` | `~/.gemini/config/skills/iswc-supplementary/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/iswc/skills/iswc-supplementary ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/iswc/skills/iswc-supplementary ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/iswc/skills/iswc-supplementary ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://iswc.umbc.edu/call-for-research-track-papers/ and to follow that page when they disagree.
