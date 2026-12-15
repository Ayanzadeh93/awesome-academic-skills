# asiacrypt-review-process

Use when anticipating Asiacrypt reviews: the two-round system with a first-round cut, area-based assignment, the conflict-of-interest policy, the rule that reviewers need not read the supplement, and what the call says about the AI policy. The pages give no review form. Does not predict scores.

Venue: **ASIACRYPT** (Cryptography).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/asiacrypt-review-process/` | `~/.claude/skills/asiacrypt-review-process/` |
| Codex | `.agents/skills/asiacrypt-review-process/` | `~/.agents/skills/asiacrypt-review-process/` |
| Antigravity | `.agents/skills/asiacrypt-review-process/` | `~/.gemini/config/skills/asiacrypt-review-process/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/asiacrypt/skills/asiacrypt-review-process ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/asiacrypt/skills/asiacrypt-review-process ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/asiacrypt/skills/asiacrypt-review-process ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://asiacrypt.iacr.org/2026/callforpapers.php and to follow that page when they disagree.
