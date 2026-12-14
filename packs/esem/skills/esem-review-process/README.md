# esem-review-process

Use when you want to know how ESEM judges papers: at least three PC reviewers plus a meta-review, double-anonymous, the five review dimensions of significance, novelty, soundness, verifiability and presentation, and desk rejection. Explains from the call and the reviewing page. Does not forecast a decision.

Venue: **ESEM** (Empirical software engineering and measurement).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/esem-review-process/` | `~/.claude/skills/esem-review-process/` |
| Codex | `.agents/skills/esem-review-process/` | `~/.agents/skills/esem-review-process/` |
| Antigravity | `.agents/skills/esem-review-process/` | `~/.gemini/config/skills/esem-review-process/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/esem/skills/esem-review-process ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/esem/skills/esem-review-process ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/esem/skills/esem-review-process ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://conf.researchr.org/track/eseiw-2026/eseiw-2026-esem---technical-track and to follow that page when they disagree.
