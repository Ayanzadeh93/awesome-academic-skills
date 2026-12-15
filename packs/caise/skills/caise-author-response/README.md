# caise-author-response

Use when a CAiSE 2027 decision arrives and you ask whether a rebuttal exists. The call describes no author response, so this covers reading the reviews, camera-ready planning and what changes are allowed after acceptance. Does not invent a response form.

Venue: **CAiSE** (Information systems engineering).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/caise-author-response/` | `~/.claude/skills/caise-author-response/` |
| Codex | `.agents/skills/caise-author-response/` | `~/.agents/skills/caise-author-response/` |
| Antigravity | `.agents/skills/caise-author-response/` | `~/.gemini/config/skills/caise-author-response/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/caise/skills/caise-author-response ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/caise/skills/caise-author-response ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/caise/skills/caise-author-response ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://caise2027seville.org/calls/papers/ and to follow that page when they disagree.
