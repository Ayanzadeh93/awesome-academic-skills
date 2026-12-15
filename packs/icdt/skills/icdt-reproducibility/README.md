# icdt-reproducibility

Use when preparing an ICDT paper for checking: the call has no reproducibility or artifact policy, makes authors accountable for the manuscript, requires AI disclosure for artifacts behind the conclusions, and asks DTiA papers for pointers to tools and repositories. Does not host files.

Venue: **ICDT** (Database theory).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/icdt-reproducibility/` | `~/.claude/skills/icdt-reproducibility/` |
| Codex | `.agents/skills/icdt-reproducibility/` | `~/.agents/skills/icdt-reproducibility/` |
| Antigravity | `.agents/skills/icdt-reproducibility/` | `~/.gemini/config/skills/icdt-reproducibility/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/icdt/skills/icdt-reproducibility ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/icdt/skills/icdt-reproducibility ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/icdt/skills/icdt-reproducibility ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://edbticdt2027.github.io/contents/ICDT_CFP.html and to follow that page when they disagree.
