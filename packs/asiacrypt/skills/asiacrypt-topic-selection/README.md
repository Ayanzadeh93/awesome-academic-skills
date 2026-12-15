# asiacrypt-topic-selection

Use when deciding whether a cryptology result fits Asiacrypt, the IACR general conference, and which of its 10 submission areas to choose: MATH, SYM, MPC, FHE, ADV, PQC, ESI, RWC, QNT or THRY. Based on the 2026 call. Does not judge correctness.

Venue: **ASIACRYPT** (Cryptography).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/asiacrypt-topic-selection/` | `~/.claude/skills/asiacrypt-topic-selection/` |
| Codex | `.agents/skills/asiacrypt-topic-selection/` | `~/.agents/skills/asiacrypt-topic-selection/` |
| Antigravity | `.agents/skills/asiacrypt-topic-selection/` | `~/.gemini/config/skills/asiacrypt-topic-selection/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/asiacrypt/skills/asiacrypt-topic-selection ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/asiacrypt/skills/asiacrypt-topic-selection ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/asiacrypt/skills/asiacrypt-topic-selection ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://asiacrypt.iacr.org/2026/callforpapers.php and to follow that page when they disagree.
