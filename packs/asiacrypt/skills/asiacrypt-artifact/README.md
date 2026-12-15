# asiacrypt-artifact

Use when preparing an Asiacrypt artifact for the optional artifact evaluation of accepted papers: submission and notification dates, the three badges, the evaluation aspects, what to bundle for software, hardware and data, and archiving at artifacts.iacr.org. Does not run the artifact.

Venue: **ASIACRYPT** (Cryptography).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/asiacrypt-artifact/` | `~/.claude/skills/asiacrypt-artifact/` |
| Codex | `.agents/skills/asiacrypt-artifact/` | `~/.agents/skills/asiacrypt-artifact/` |
| Antigravity | `.agents/skills/asiacrypt-artifact/` | `~/.gemini/config/skills/asiacrypt-artifact/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/asiacrypt/skills/asiacrypt-artifact ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/asiacrypt/skills/asiacrypt-artifact ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/asiacrypt/skills/asiacrypt-artifact ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://asiacrypt.iacr.org/2026/callforpapers.php and to follow that page when they disagree.
