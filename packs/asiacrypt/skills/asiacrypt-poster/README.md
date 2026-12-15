# asiacrypt-poster

Use when asked about posters at Asiacrypt: the 2026 call and submission pages describe no poster session, so this skill says what is not stated, where to ask, and how to prepare a poster if the organizers announce one. Does not invent a poster track.

Venue: **ASIACRYPT** (Cryptography).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/asiacrypt-poster/` | `~/.claude/skills/asiacrypt-poster/` |
| Codex | `.agents/skills/asiacrypt-poster/` | `~/.agents/skills/asiacrypt-poster/` |
| Antigravity | `.agents/skills/asiacrypt-poster/` | `~/.gemini/config/skills/asiacrypt-poster/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/asiacrypt/skills/asiacrypt-poster ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/asiacrypt/skills/asiacrypt-poster ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/asiacrypt/skills/asiacrypt-poster ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://asiacrypt.iacr.org/2026/callforpapers.php and to follow that page when they disagree.
