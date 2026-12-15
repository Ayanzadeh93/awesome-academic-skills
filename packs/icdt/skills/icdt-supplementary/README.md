# icdt-supplementary

Use when deciding what goes beyond the ICDT page limit: one clearly marked appendix read at the committee's discretion, no online appendices, and no other supplement channel in the call. Says where each kind of content goes. Does not trim the paper.

Venue: **ICDT** (Database theory).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/icdt-supplementary/` | `~/.claude/skills/icdt-supplementary/` |
| Codex | `.agents/skills/icdt-supplementary/` | `~/.agents/skills/icdt-supplementary/` |
| Antigravity | `.agents/skills/icdt-supplementary/` | `~/.gemini/config/skills/icdt-supplementary/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/icdt/skills/icdt-supplementary ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/icdt/skills/icdt-supplementary ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/icdt/skills/icdt-supplementary ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://edbticdt2027.github.io/contents/ICDT_CFP.html and to follow that page when they disagree.
