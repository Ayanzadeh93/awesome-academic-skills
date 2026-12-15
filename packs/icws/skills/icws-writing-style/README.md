# icws-writing-style

Use when writing an ICWS paper: IEEE two-column style on US Letter, page ranges by paper type, five to eight keywords, a clear service contribution, and the AI-content disclosure in the acknowledgments. Does not rewrite the paper.

Venue: **ICWS** (Web and service computing).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/icws-writing-style/` | `~/.claude/skills/icws-writing-style/` |
| Codex | `.agents/skills/icws-writing-style/` | `~/.agents/skills/icws-writing-style/` |
| Antigravity | `.agents/skills/icws-writing-style/` | `~/.gemini/config/skills/icws-writing-style/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/icws/skills/icws-writing-style ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/icws/skills/icws-writing-style ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/icws/skills/icws-writing-style ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://services.conferences.computer.org/2026/icws/icws-call-for-papers/ and to follow that page when they disagree.
