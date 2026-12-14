# esem-experiments

Use when designing or auditing the empirical method of an ESEM paper: choosing the method for the question, sampling, instruments, analysis plan, qualitative rigour, effect sizes and validity threats. Does not run the study.

Venue: **ESEM** (Empirical software engineering and measurement).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/esem-experiments/` | `~/.claude/skills/esem-experiments/` |
| Codex | `.agents/skills/esem-experiments/` | `~/.agents/skills/esem-experiments/` |
| Antigravity | `.agents/skills/esem-experiments/` | `~/.gemini/config/skills/esem-experiments/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/esem/skills/esem-experiments ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/esem/skills/esem-experiments ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/esem/skills/esem-experiments ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://conf.researchr.org/track/eseiw-2026/eseiw-2026-esem---technical-track and to follow that page when they disagree.
