# icdt-related-work

Use when positioning an ICDT paper: results must be unpublished and not under submission elsewhere, own prior work is cited like anyone else's, anonymized citations are allowed for privileged systems, and preprints are allowed but not labelled. Does not choose citations.

Venue: **ICDT** (Database theory).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/icdt-related-work/` | `~/.claude/skills/icdt-related-work/` |
| Codex | `.agents/skills/icdt-related-work/` | `~/.agents/skills/icdt-related-work/` |
| Antigravity | `.agents/skills/icdt-related-work/` | `~/.gemini/config/skills/icdt-related-work/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/icdt/skills/icdt-related-work ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/icdt/skills/icdt-related-work ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/icdt/skills/icdt-related-work ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://edbticdt2027.github.io/contents/ICDT_CFP.html and to follow that page when they disagree.
