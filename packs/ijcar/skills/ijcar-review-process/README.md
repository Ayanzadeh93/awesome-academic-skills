# ijcar-review-process

Use when anticipating IJCAR reviews: the page names three program chairs and a rebuttal before notification, and states no criteria, number of reviewers, anonymity or score scale. Says what is and is not stated. Does not predict scores.

Venue: **IJCAR** (Automated reasoning).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/ijcar-review-process/` | `~/.claude/skills/ijcar-review-process/` |
| Codex | `.agents/skills/ijcar-review-process/` | `~/.agents/skills/ijcar-review-process/` |
| Antigravity | `.agents/skills/ijcar-review-process/` | `~/.gemini/config/skills/ijcar-review-process/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/ijcar/skills/ijcar-review-process ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/ijcar/skills/ijcar-review-process ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/ijcar/skills/ijcar-review-process ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://tableaux-conf.github.io/web/ijcar-2026 and to follow that page when they disagree.
