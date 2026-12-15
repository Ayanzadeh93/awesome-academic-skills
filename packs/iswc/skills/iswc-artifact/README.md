# iswc-artifact

Use when asked about ISWC artifacts: the research-track call has no artifact-evaluation or badge process, and relies on the Supplemental Material Statement that reviewers check. Says what is and is not stated, and points to the Resource track name. These are the 2024 rules. Does not invent an artifact process.

Venue: **ISWC** (Semantic Web and knowledge graphs).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/iswc-artifact/` | `~/.claude/skills/iswc-artifact/` |
| Codex | `.agents/skills/iswc-artifact/` | `~/.agents/skills/iswc-artifact/` |
| Antigravity | `.agents/skills/iswc-artifact/` | `~/.gemini/config/skills/iswc-artifact/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/iswc/skills/iswc-artifact ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/iswc/skills/iswc-artifact ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/iswc/skills/iswc-artifact ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://iswc.umbc.edu/call-for-research-track-papers/ and to follow that page when they disagree.
