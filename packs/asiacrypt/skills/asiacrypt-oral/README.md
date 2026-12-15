# asiacrypt-oral

Use when preparing an Asiacrypt talk: the presentation guarantee, video recording of the presentation, student registration waiver for presenting authors and how to plan the talk when the call states no length. Does not set the slot.

Venue: **ASIACRYPT** (Cryptography).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/asiacrypt-oral/` | `~/.claude/skills/asiacrypt-oral/` |
| Codex | `.agents/skills/asiacrypt-oral/` | `~/.agents/skills/asiacrypt-oral/` |
| Antigravity | `.agents/skills/asiacrypt-oral/` | `~/.gemini/config/skills/asiacrypt-oral/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/asiacrypt/skills/asiacrypt-oral ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/asiacrypt/skills/asiacrypt-oral ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/asiacrypt/skills/asiacrypt-oral ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://asiacrypt.iacr.org/2026/callforpapers.php and to follow that page when they disagree.
