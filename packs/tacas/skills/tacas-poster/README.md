# tacas-poster

Use when designing a poster for ETAPS 2027, where the call says poster and tool demo sessions are organised over the week, for a TACAS result. One claim, one pipeline diagram, a spoken tour and a QR code to the artifact. Does not assume a board size, which the call does not state.

Venue: **TACAS** (Verification and analysis tools).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/tacas-poster/` | `~/.claude/skills/tacas-poster/` |
| Codex | `.agents/skills/tacas-poster/` | `~/.agents/skills/tacas-poster/` |
| Antigravity | `.agents/skills/tacas-poster/` | `~/.gemini/config/skills/tacas-poster/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/tacas/skills/tacas-poster ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/tacas/skills/tacas-poster ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/tacas/skills/tacas-poster ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://etaps.org/2027/conferences/tacas/ and to follow that page when they disagree.
