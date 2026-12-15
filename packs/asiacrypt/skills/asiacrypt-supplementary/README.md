# asiacrypt-supplementary

Use when deciding what goes into Asiacrypt supplementary material: the optional clearly marked appendix or separate file, the lack of a page limit, the committee's freedom not to read it, and the invitation to include earlier IACR reviews. Does not pack the paper.

Venue: **ASIACRYPT** (Cryptography).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/asiacrypt-supplementary/` | `~/.claude/skills/asiacrypt-supplementary/` |
| Codex | `.agents/skills/asiacrypt-supplementary/` | `~/.agents/skills/asiacrypt-supplementary/` |
| Antigravity | `.agents/skills/asiacrypt-supplementary/` | `~/.gemini/config/skills/asiacrypt-supplementary/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/asiacrypt/skills/asiacrypt-supplementary ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/asiacrypt/skills/asiacrypt-supplementary ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/asiacrypt/skills/asiacrypt-supplementary ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://asiacrypt.iacr.org/2026/callforpapers.php and to follow that page when they disagree.
