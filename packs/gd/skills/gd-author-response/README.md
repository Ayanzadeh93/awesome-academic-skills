# gd-author-response

Use when a GD decision arrives and you ask whether a rebuttal exists. The 2026 call describes no author response, so this covers reading the reviews, the camera-ready, the poster path and what to do after a rejection. Does not invent a response form.

Venue: **GD** (Graph drawing and network visualization).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/gd-author-response/` | `~/.claude/skills/gd-author-response/` |
| Codex | `.agents/skills/gd-author-response/` | `~/.agents/skills/gd-author-response/` |
| Antigravity | `.agents/skills/gd-author-response/` | `~/.gemini/config/skills/gd-author-response/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/gd/skills/gd-author-response ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/gd/skills/gd-author-response ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/gd/skills/gd-author-response ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://graphdrawing.github.io/gd2026/pages/cfp and to follow that page when they disagree.
