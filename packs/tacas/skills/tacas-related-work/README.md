# tacas-related-work

Use when writing or auditing the related-work and comparison material of a TACAS paper, especially the tool-paper requirement to compare with other tools and with previous versions of the same tool. Builds a comparison table with versions and configurations. Does not claim completeness of any survey.

Venue: **TACAS** (Verification and analysis tools).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/tacas-related-work/` | `~/.claude/skills/tacas-related-work/` |
| Codex | `.agents/skills/tacas-related-work/` | `~/.agents/skills/tacas-related-work/` |
| Antigravity | `.agents/skills/tacas-related-work/` | `~/.gemini/config/skills/tacas-related-work/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/tacas/skills/tacas-related-work ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/tacas/skills/tacas-related-work ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/tacas/skills/tacas-related-work ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://etaps.org/2027/conferences/tacas/ and to follow that page when they disagree.
