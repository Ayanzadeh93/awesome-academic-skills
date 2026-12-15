# tacas-camera-ready

Use when preparing the TACAS 2027 final version due 25 January 2027: LNCS ARCoSS proceedings, gold open access under CC-BY, the data availability statement with DOIs, artifact badges on the title page and registration of an attending author. Does not state a final page limit, which the call does not give.

Venue: **TACAS** (Verification and analysis tools).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/tacas-camera-ready/` | `~/.claude/skills/tacas-camera-ready/` |
| Codex | `.agents/skills/tacas-camera-ready/` | `~/.agents/skills/tacas-camera-ready/` |
| Antigravity | `.agents/skills/tacas-camera-ready/` | `~/.gemini/config/skills/tacas-camera-ready/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/tacas/skills/tacas-camera-ready ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/tacas/skills/tacas-camera-ready ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/tacas/skills/tacas-camera-ready ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://etaps.org/2027/conferences/tacas/ and to follow that page when they disagree.
