# usenix-atc-camera-ready

Use when preparing an accepted USENIX ATC paper: shepherd review, 13 pages for full and 7 for short papers, embedded fonts, OCR, no page numbers, HotCRP certification of title, authors and abstract, consent to publish and the optional two-page artifact appendix. Reports blockers. Does not edit.

Venue: **USENIX ATC** (Computer systems).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/usenix-atc-camera-ready/` | `~/.claude/skills/usenix-atc-camera-ready/` |
| Codex | `.agents/skills/usenix-atc-camera-ready/` | `~/.agents/skills/usenix-atc-camera-ready/` |
| Antigravity | `.agents/skills/usenix-atc-camera-ready/` | `~/.gemini/config/skills/usenix-atc-camera-ready/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/usenix-atc/skills/usenix-atc-camera-ready ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/usenix-atc/skills/usenix-atc-camera-ready ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/usenix-atc/skills/usenix-atc-camera-ready ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://www.usenix.org/conference/atc25/call-for-papers and to follow that page when they disagree.
