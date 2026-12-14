# esem-topic-selection

Use when judging whether a paper belongs at ESEM, the International Symposium on Empirical Software Engineering and Measurement, and whether the technical, emerging results, registered reports, practice or journal-first track fits; or whether ICSE, FSE, EMSE or another venue is better. Does not draft the paper.

Venue: **ESEM** (Empirical software engineering and measurement).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/esem-topic-selection/` | `~/.claude/skills/esem-topic-selection/` |
| Codex | `.agents/skills/esem-topic-selection/` | `~/.agents/skills/esem-topic-selection/` |
| Antigravity | `.agents/skills/esem-topic-selection/` | `~/.gemini/config/skills/esem-topic-selection/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/esem/skills/esem-topic-selection ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/esem/skills/esem-topic-selection ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/esem/skills/esem-topic-selection ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://conf.researchr.org/track/eseiw-2026/eseiw-2026-esem---technical-track and to follow that page when they disagree.
