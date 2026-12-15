# iswc-camera-ready

Use when preparing an accepted ISWC paper: add authors and acknowledgments back, provide semantic annotations, publish supplemental material in a repository, register and present. The 2024 camera-ready date was 31 July. These are the 2024 rules. Reports blockers. Does not edit.

Venue: **ISWC** (Semantic Web and knowledge graphs).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/iswc-camera-ready/` | `~/.claude/skills/iswc-camera-ready/` |
| Codex | `.agents/skills/iswc-camera-ready/` | `~/.agents/skills/iswc-camera-ready/` |
| Antigravity | `.agents/skills/iswc-camera-ready/` | `~/.gemini/config/skills/iswc-camera-ready/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/iswc/skills/iswc-camera-ready ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/iswc/skills/iswc-camera-ready ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/iswc/skills/iswc-camera-ready ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://iswc.umbc.edu/call-for-research-track-papers/ and to follow that page when they disagree.
