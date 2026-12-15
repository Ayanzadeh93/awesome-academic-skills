# sdm-artifact

Use when asked about SDM artifact evaluation: the call copy describes none. Says what is and is not stated and how to handle code under triple-blind review. Does not invent an artifact process.

Venue: **SDM** (Data mining).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/sdm-artifact/` | `~/.claude/skills/sdm-artifact/` |
| Codex | `.agents/skills/sdm-artifact/` | `~/.agents/skills/sdm-artifact/` |
| Antigravity | `.agents/skills/sdm-artifact/` | `~/.gemini/config/skills/sdm-artifact/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/sdm/skills/sdm-artifact ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/sdm/skills/sdm-artifact ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/sdm/skills/sdm-artifact ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://lists.tu-clausthal.de/pipermail/ifi-ci-event/Week-of-Mon-20260330/009649.html and to follow that page when they disagree.
