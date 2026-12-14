# esem-reproducibility

Use when making an ESEM paper open by default: the mandatory Data Availability section after the Conclusion, open versus partially open artifacts, a permanent identifier, a README and pipeline, and anonymous submission of artifacts. Does not certify results.

Venue: **ESEM** (Empirical software engineering and measurement).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/esem-reproducibility/` | `~/.claude/skills/esem-reproducibility/` |
| Codex | `.agents/skills/esem-reproducibility/` | `~/.agents/skills/esem-reproducibility/` |
| Antigravity | `.agents/skills/esem-reproducibility/` | `~/.gemini/config/skills/esem-reproducibility/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/esem/skills/esem-reproducibility ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/esem/skills/esem-reproducibility ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/esem/skills/esem-reproducibility ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://conf.researchr.org/track/eseiw-2026/eseiw-2026-esem---technical-track and to follow that page when they disagree.
