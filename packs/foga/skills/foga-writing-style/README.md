# foga-writing-style

Use when drafting a FOGA paper: the selection criteria of originality, correctness, clarity, significance and quality of presentation, double-blind neutrality when citing prior work, and mandatory CCS concepts and keywords. Does not write the text.

Venue: **FOGA** (Evolutionary computation theory).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/foga-writing-style/` | `~/.claude/skills/foga-writing-style/` |
| Codex | `.agents/skills/foga-writing-style/` | `~/.agents/skills/foga-writing-style/` |
| Antigravity | `.agents/skills/foga-writing-style/` | `~/.gemini/config/skills/foga-writing-style/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/foga/skills/foga-writing-style ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/foga/skills/foga-writing-style ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/foga/skills/foga-writing-style ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://naco.liacs.nl/foga2025/submission and to follow that page when they disagree.
