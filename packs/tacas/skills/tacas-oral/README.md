# tacas-oral

Use when preparing the TACAS 2027 presentation of an accepted paper: the on-site requirement, audience mix of verification, tools and case studies, a demo plan for tool papers and a Q&A rehearsal. Does not state a talk length, which the call does not give.

Venue: **TACAS** (Verification and analysis tools).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/tacas-oral/` | `~/.claude/skills/tacas-oral/` |
| Codex | `.agents/skills/tacas-oral/` | `~/.agents/skills/tacas-oral/` |
| Antigravity | `.agents/skills/tacas-oral/` | `~/.gemini/config/skills/tacas-oral/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/tacas/skills/tacas-oral ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/tacas/skills/tacas-oral ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/tacas/skills/tacas-oral ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://etaps.org/2027/conferences/tacas/ and to follow that page when they disagree.
