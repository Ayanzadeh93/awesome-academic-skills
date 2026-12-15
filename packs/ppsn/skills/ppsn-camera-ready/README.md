# ppsn-camera-ready

Use when preparing the PPSN camera-ready due 12 June in the 2026 cycle: Springer LNCS volumes, the licence-to-publish rules on preprints and the Version of Record link, the poster requirement and registration. Does not state a camera-ready page limit, which the pages read do not give.

Venue: **PPSN** (Evolutionary computation).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/ppsn-camera-ready/` | `~/.claude/skills/ppsn-camera-ready/` |
| Codex | `.agents/skills/ppsn-camera-ready/` | `~/.agents/skills/ppsn-camera-ready/` |
| Antigravity | `.agents/skills/ppsn-camera-ready/` | `~/.gemini/config/skills/ppsn-camera-ready/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/ppsn/skills/ppsn-camera-ready ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/ppsn/skills/ppsn-camera-ready ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/ppsn/skills/ppsn-camera-ready ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://ppsn2026.disi.unitn.it/ and to follow that page when they disagree.
