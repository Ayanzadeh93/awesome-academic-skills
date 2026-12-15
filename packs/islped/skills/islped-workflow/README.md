# islped-workflow

Use when planning an ISLPED submission against the 2026 schedule: abstract, full paper, notification, camera-ready and the design contest, with an extension of two days on the abstract and paper. Plans backwards from the dates. Does not write the paper.

Venue: **ISLPED** (Low power electronics and design).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/islped-workflow/` | `~/.claude/skills/islped-workflow/` |
| Codex | `.agents/skills/islped-workflow/` | `~/.agents/skills/islped-workflow/` |
| Antigravity | `.agents/skills/islped-workflow/` | `~/.gemini/config/skills/islped-workflow/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/islped/skills/islped-workflow ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/islped/skills/islped-workflow ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/islped/skills/islped-workflow ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://islped.org/2026/call-for-papers/ and to follow that page when they disagree.
