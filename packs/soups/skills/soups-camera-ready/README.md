# soups-camera-ready

Use when preparing an accepted SOUPS paper: the final PDF deadline, 12 plus 20 page limits, embedded fonts, OCR, no page numbers, HotCRP title-author-abstract certification, the consent to publish form and permissions for third-party images. Reports blockers. Does not edit.

Venue: **SOUPS** (Usable privacy and security).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/soups-camera-ready/` | `~/.claude/skills/soups-camera-ready/` |
| Codex | `.agents/skills/soups-camera-ready/` | `~/.agents/skills/soups-camera-ready/` |
| Antigravity | `.agents/skills/soups-camera-ready/` | `~/.gemini/config/skills/soups-camera-ready/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/soups/skills/soups-camera-ready ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/soups/skills/soups-camera-ready ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/soups/skills/soups-camera-ready ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://www.usenix.org/conference/soups2025/call-for-papers and to follow that page when they disagree.
