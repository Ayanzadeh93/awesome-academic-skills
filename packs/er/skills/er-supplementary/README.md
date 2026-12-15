# er-supplementary

Use when deciding what extra material accompanies an ER paper: the call mentions anonymized online supplementary material but states no page limit or upload rule, and the page limits include references. Does not trim the paper.

Venue: **ER** (Conceptual modeling).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/er-supplementary/` | `~/.claude/skills/er-supplementary/` |
| Codex | `.agents/skills/er-supplementary/` | `~/.agents/skills/er-supplementary/` |
| Antigravity | `.agents/skills/er-supplementary/` | `~/.gemini/config/skills/er-supplementary/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/er/skills/er-supplementary ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/er/skills/er-supplementary ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/er/skills/er-supplementary ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://er2026.org/cfp.html and to follow that page when they disagree.
