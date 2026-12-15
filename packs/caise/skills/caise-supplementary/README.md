# caise-supplementary

Use when deciding what stays in the 14-page CAiSE paper and what moves to linked supplementary material, given that the limit includes figures and appendices and only references are excluded. Does not allow extra pages, since the call gives none.

Venue: **CAiSE** (Information systems engineering).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/caise-supplementary/` | `~/.claude/skills/caise-supplementary/` |
| Codex | `.agents/skills/caise-supplementary/` | `~/.agents/skills/caise-supplementary/` |
| Antigravity | `.agents/skills/caise-supplementary/` | `~/.gemini/config/skills/caise-supplementary/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/caise/skills/caise-supplementary ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/caise/skills/caise-supplementary ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/caise/skills/caise-supplementary ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://caise2027seville.org/calls/papers/ and to follow that page when they disagree.
