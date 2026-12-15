# rtas-oral

Use when preparing the RTAS talk: in-person presentation by at least one author, no pre-recorded video, papers not presented removed from IEEE Xplore, in Boulder as part of CPS-IoT Week. The pages give no talk length, so the structure is advice. Does not state a duration.

Venue: **RTAS** (Real-time and embedded systems).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/rtas-oral/` | `~/.claude/skills/rtas-oral/` |
| Codex | `.agents/skills/rtas-oral/` | `~/.agents/skills/rtas-oral/` |
| Antigravity | `.agents/skills/rtas-oral/` | `~/.gemini/config/skills/rtas-oral/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/rtas/skills/rtas-oral ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/rtas/skills/rtas-oral ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/rtas/skills/rtas-oral ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://2027.rtas.org/cfp/ and to follow that page when they disagree.
