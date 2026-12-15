# ppsn-author-response

Use when a PPSN decision arrives and you ask whether a rebuttal exists. The 2026 pages describe no author response, so this covers reading the reviews, preparing the camera-ready and planning the poster. Does not invent a response form.

Venue: **PPSN** (Evolutionary computation).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/ppsn-author-response/` | `~/.claude/skills/ppsn-author-response/` |
| Codex | `.agents/skills/ppsn-author-response/` | `~/.agents/skills/ppsn-author-response/` |
| Antigravity | `.agents/skills/ppsn-author-response/` | `~/.gemini/config/skills/ppsn-author-response/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/ppsn/skills/ppsn-author-response ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/ppsn/skills/ppsn-author-response ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/ppsn/skills/ppsn-author-response ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://ppsn2026.disi.unitn.it/ and to follow that page when they disagree.
