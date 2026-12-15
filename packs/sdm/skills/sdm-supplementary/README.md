# sdm-supplementary

Use when deciding what goes beyond SDM's eight pages: references and appendices are unlimited but may not be reviewed, and the call copy mentions no separate supplementary file. Says where each kind of content goes. Does not trim the paper.

Venue: **SDM** (Data mining).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/sdm-supplementary/` | `~/.claude/skills/sdm-supplementary/` |
| Codex | `.agents/skills/sdm-supplementary/` | `~/.agents/skills/sdm-supplementary/` |
| Antigravity | `.agents/skills/sdm-supplementary/` | `~/.gemini/config/skills/sdm-supplementary/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/sdm/skills/sdm-supplementary ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/sdm/skills/sdm-supplementary ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/sdm/skills/sdm-supplementary ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://lists.tu-clausthal.de/pipermail/ifi-ci-event/Week-of-Mon-20260330/009649.html and to follow that page when they disagree.
