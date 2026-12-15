# tacas-submission

Use when auditing the final PDF and EasyChair entry for a TACAS 2027 paper: LNCS format, 18 or 6 pages excluding the bibliography, the data availability statement, double-blind rules for research papers, conflicts of interest and the five-paper cap. Reports blockers. Does not edit the paper.

Venue: **TACAS** (Verification and analysis tools).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/tacas-submission/` | `~/.claude/skills/tacas-submission/` |
| Codex | `.agents/skills/tacas-submission/` | `~/.agents/skills/tacas-submission/` |
| Antigravity | `.agents/skills/tacas-submission/` | `~/.gemini/config/skills/tacas-submission/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/tacas/skills/tacas-submission ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/tacas/skills/tacas-submission ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/tacas/skills/tacas-submission ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://etaps.org/2027/conferences/tacas/ and to follow that page when they disagree.
