# tacas-supplementary

Use when deciding what goes in the TACAS optional appendix, the paper body, the data availability statement and the artifact, given that page limits exclude the bibliography and the call allows an optional appendix. Does not state an appendix length, which the call does not give.

Venue: **TACAS** (Verification and analysis tools).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/tacas-supplementary/` | `~/.claude/skills/tacas-supplementary/` |
| Codex | `.agents/skills/tacas-supplementary/` | `~/.agents/skills/tacas-supplementary/` |
| Antigravity | `.agents/skills/tacas-supplementary/` | `~/.gemini/config/skills/tacas-supplementary/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/tacas/skills/tacas-supplementary ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/tacas/skills/tacas-supplementary ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/tacas/skills/tacas-supplementary ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://etaps.org/2027/conferences/tacas/ and to follow that page when they disagree.
