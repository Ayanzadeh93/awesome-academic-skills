# tacas-workflow

Use when planning the TACAS 2027 cycle from the 15 October 2026 paper deadline through rebuttal, notification and the January final version, including the mandatory tool artifact two weeks after submission. Builds a dated plan from the firm deadlines. Does not extend any deadline.

Venue: **TACAS** (Verification and analysis tools).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/tacas-workflow/` | `~/.claude/skills/tacas-workflow/` |
| Codex | `.agents/skills/tacas-workflow/` | `~/.agents/skills/tacas-workflow/` |
| Antigravity | `.agents/skills/tacas-workflow/` | `~/.gemini/config/skills/tacas-workflow/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/tacas/skills/tacas-workflow ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/tacas/skills/tacas-workflow ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/tacas/skills/tacas-workflow ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://etaps.org/2027/conferences/tacas/ and to follow that page when they disagree.
