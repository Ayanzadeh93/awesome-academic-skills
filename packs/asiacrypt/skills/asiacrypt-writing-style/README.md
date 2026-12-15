# asiacrypt-writing-style

Use when writing or revising an Asiacrypt paper: an introduction a non-expert can follow, a high-level overview of the arguments and techniques, clear motivation, definitions and proofs a committee can verify in a short window, and the structure the call prescribes. Does not rewrite the paper.

Venue: **ASIACRYPT** (Cryptography).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/asiacrypt-writing-style/` | `~/.claude/skills/asiacrypt-writing-style/` |
| Codex | `.agents/skills/asiacrypt-writing-style/` | `~/.agents/skills/asiacrypt-writing-style/` |
| Antigravity | `.agents/skills/asiacrypt-writing-style/` | `~/.gemini/config/skills/asiacrypt-writing-style/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/asiacrypt/skills/asiacrypt-writing-style ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/asiacrypt/skills/asiacrypt-writing-style ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/asiacrypt/skills/asiacrypt-writing-style ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://asiacrypt.iacr.org/2026/callforpapers.php and to follow that page when they disagree.
