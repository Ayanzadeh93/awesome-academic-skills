# tacas-review-process

Use when you need to understand how a TACAS 2027 paper is reviewed: double-blind scope, conflicts, the author rebuttal, the weight of artifact evaluation for tool papers and desk-rejection triggers. States what the call does not say about reviewers. Does not predict outcomes.

Venue: **TACAS** (Verification and analysis tools).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/tacas-review-process/` | `~/.claude/skills/tacas-review-process/` |
| Codex | `.agents/skills/tacas-review-process/` | `~/.agents/skills/tacas-review-process/` |
| Antigravity | `.agents/skills/tacas-review-process/` | `~/.gemini/config/skills/tacas-review-process/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/tacas/skills/tacas-review-process ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/tacas/skills/tacas-review-process ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/tacas/skills/tacas-review-process ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://etaps.org/2027/conferences/tacas/ and to follow that page when they disagree.
