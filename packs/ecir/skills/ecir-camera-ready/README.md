# ecir-camera-ready

Use when preparing an accepted ECIR paper for Springer LNCS: 13 pages plus references, appendices before references, ORCIDs, the signed License to Publish, registration and in-person presentation. Uses the 2027 dates as the template for the cycle.

Venue: **ECIR** (Information retrieval).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/ecir-camera-ready/` | `~/.claude/skills/ecir-camera-ready/` |
| Codex | `.agents/skills/ecir-camera-ready/` | `~/.agents/skills/ecir-camera-ready/` |
| Antigravity | `.agents/skills/ecir-camera-ready/` | `~/.gemini/config/skills/ecir-camera-ready/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/ecir/skills/ecir-camera-ready ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/ecir/skills/ecir-camera-ready ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/ecir/skills/ecir-camera-ready ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://www.ecir2027.co.uk/call-for-full-papers and to follow that page when they disagree.
