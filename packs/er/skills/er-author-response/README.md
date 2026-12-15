# er-author-response

Use when asked about an author response at ER: the 2026 call describes no rebuttal phase, only notification on 14 July and camera-ready on 28 July, and offers a second round only in the Doctoral Symposium. This skill says what is and is not stated and how to prepare revisions. Does not invent a rebuttal.

Venue: **ER** (Conceptual modeling).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/er-author-response/` | `~/.claude/skills/er-author-response/` |
| Codex | `.agents/skills/er-author-response/` | `~/.agents/skills/er-author-response/` |
| Antigravity | `.agents/skills/er-author-response/` | `~/.gemini/config/skills/er-author-response/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/er/skills/er-author-response ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/er/skills/er-author-response ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/er/skills/er-author-response ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://er2026.org/cfp.html and to follow that page when they disagree.
