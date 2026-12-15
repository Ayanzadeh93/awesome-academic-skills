# asiacrypt-camera-ready

Use when preparing an accepted Asiacrypt paper: the LNCS proceedings version of at most 28 pages, the IACR copyright assignment, the guarantee to present and video recording, AI-use disclosure, the 14 September 2026 deadline and the student stipend. The call gives no detailed camera-ready procedure. Does not state one.

Venue: **ASIACRYPT** (Cryptography).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/asiacrypt-camera-ready/` | `~/.claude/skills/asiacrypt-camera-ready/` |
| Codex | `.agents/skills/asiacrypt-camera-ready/` | `~/.agents/skills/asiacrypt-camera-ready/` |
| Antigravity | `.agents/skills/asiacrypt-camera-ready/` | `~/.gemini/config/skills/asiacrypt-camera-ready/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/asiacrypt/skills/asiacrypt-camera-ready ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/asiacrypt/skills/asiacrypt-camera-ready ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/asiacrypt/skills/asiacrypt-camera-ready ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://asiacrypt.iacr.org/2026/callforpapers.php and to follow that page when they disagree.
