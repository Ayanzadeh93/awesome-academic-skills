# islped-author-response

Use when asked about an author response at ISLPED: the 2026 call and home page describe none, only notification on 18 May and camera-ready on 15 June. This skill says what is and is not stated and how to prepare the revision. Does not invent a rebuttal.

Venue: **ISLPED** (Low power electronics and design).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/islped-author-response/` | `~/.claude/skills/islped-author-response/` |
| Codex | `.agents/skills/islped-author-response/` | `~/.agents/skills/islped-author-response/` |
| Antigravity | `.agents/skills/islped-author-response/` | `~/.gemini/config/skills/islped-author-response/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/islped/skills/islped-author-response ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/islped/skills/islped-author-response ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/islped/skills/islped-author-response ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://islped.org/2026/call-for-papers/ and to follow that page when they disagree.
