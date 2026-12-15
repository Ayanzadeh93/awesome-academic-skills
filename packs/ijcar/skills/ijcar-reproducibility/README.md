# ijcar-reproducibility

Use when preparing IJCAR results for checking: the page states no reproducibility or availability rule, so this lists what to release for proofs and systems and what to ask the chairs. Does not host files.

Venue: **IJCAR** (Automated reasoning).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/ijcar-reproducibility/` | `~/.claude/skills/ijcar-reproducibility/` |
| Codex | `.agents/skills/ijcar-reproducibility/` | `~/.agents/skills/ijcar-reproducibility/` |
| Antigravity | `.agents/skills/ijcar-reproducibility/` | `~/.gemini/config/skills/ijcar-reproducibility/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/ijcar/skills/ijcar-reproducibility ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/ijcar/skills/ijcar-reproducibility ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/ijcar/skills/ijcar-reproducibility ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://tableaux-conf.github.io/web/ijcar-2026 and to follow that page when they disagree.
