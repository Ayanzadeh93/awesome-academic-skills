# caise-writing-style

Use when drafting a CAiSE 2027 paper: the three paper types, explicit problem, real-world impact and research method, positioning in the wider IS Engineering context, third-person self-citation, keywords and the AI usage statement. Does not rewrite prose for you.

Venue: **CAiSE** (Information systems engineering).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/caise-writing-style/` | `~/.claude/skills/caise-writing-style/` |
| Codex | `.agents/skills/caise-writing-style/` | `~/.agents/skills/caise-writing-style/` |
| Antigravity | `.agents/skills/caise-writing-style/` | `~/.gemini/config/skills/caise-writing-style/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/caise/skills/caise-writing-style ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/caise/skills/caise-writing-style ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/caise/skills/caise-writing-style ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://caise2027seville.org/calls/papers/ and to follow that page when they disagree.
