# asiacrypt-related-work

Use when writing or auditing related work for an Asiacrypt submission: citing in the third person, not omitting or masking your own earlier work, handling an ePrint version and responses to earlier IACR reviews, and comparing schemes on assumptions and costs. Does not search the literature.

Venue: **ASIACRYPT** (Cryptography).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/asiacrypt-related-work/` | `~/.claude/skills/asiacrypt-related-work/` |
| Codex | `.agents/skills/asiacrypt-related-work/` | `~/.agents/skills/asiacrypt-related-work/` |
| Antigravity | `.agents/skills/asiacrypt-related-work/` | `~/.gemini/config/skills/asiacrypt-related-work/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/asiacrypt/skills/asiacrypt-related-work ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/asiacrypt/skills/asiacrypt-related-work ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/asiacrypt/skills/asiacrypt-related-work ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://asiacrypt.iacr.org/2026/callforpapers.php and to follow that page when they disagree.
