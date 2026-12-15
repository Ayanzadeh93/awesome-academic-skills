# asiacrypt-workflow

Use when planning an Asiacrypt submission against the 2026 two-round schedule: one deadline, a first-round notification, a text rebuttal for papers that advance, final notification, then camera-ready and optional artifacts. Plans backwards from the dates. Does not write the paper.

Venue: **ASIACRYPT** (Cryptography).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/asiacrypt-workflow/` | `~/.claude/skills/asiacrypt-workflow/` |
| Codex | `.agents/skills/asiacrypt-workflow/` | `~/.agents/skills/asiacrypt-workflow/` |
| Antigravity | `.agents/skills/asiacrypt-workflow/` | `~/.gemini/config/skills/asiacrypt-workflow/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/asiacrypt/skills/asiacrypt-workflow ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/asiacrypt/skills/asiacrypt-workflow ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/asiacrypt/skills/asiacrypt-workflow ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://asiacrypt.iacr.org/2026/callforpapers.php and to follow that page when they disagree.
