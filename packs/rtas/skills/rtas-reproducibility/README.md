# rtas-reproducibility

Use when making an RTAS paper repeatable: platform and kernel configuration, task sets and traces, analysis inputs, a package for the optional artifact evaluation and an anonymous supplement uploaded to HotCRP. The call has no checklist. Does not run a checker.

Venue: **RTAS** (Real-time and embedded systems).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/rtas-reproducibility/` | `~/.claude/skills/rtas-reproducibility/` |
| Codex | `.agents/skills/rtas-reproducibility/` | `~/.agents/skills/rtas-reproducibility/` |
| Antigravity | `.agents/skills/rtas-reproducibility/` | `~/.gemini/config/skills/rtas-reproducibility/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/rtas/skills/rtas-reproducibility ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/rtas/skills/rtas-reproducibility ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/rtas/skills/rtas-reproducibility ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://2027.rtas.org/cfp/ and to follow that page when they disagree.
