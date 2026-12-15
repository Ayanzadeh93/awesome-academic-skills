# icws-author-response

Use when asked about an author response at ICWS: the 2026 pages describe none, only notification on 10 May and a camera-ready date, plus possible conditional acceptance as a short paper. This skill says what is and is not stated and how to prepare the revision. Does not invent a rebuttal.

Venue: **ICWS** (Web and service computing).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/icws-author-response/` | `~/.claude/skills/icws-author-response/` |
| Codex | `.agents/skills/icws-author-response/` | `~/.agents/skills/icws-author-response/` |
| Antigravity | `.agents/skills/icws-author-response/` | `~/.gemini/config/skills/icws-author-response/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/icws/skills/icws-author-response ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/icws/skills/icws-author-response ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/icws/skills/icws-author-response ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://services.conferences.computer.org/2026/icws/icws-call-for-papers/ and to follow that page when they disagree.
