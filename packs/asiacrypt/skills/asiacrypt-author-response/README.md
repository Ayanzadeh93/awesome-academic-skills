# asiacrypt-author-response

Use when writing the Asiacrypt rebuttal after the first-round notification: a text-based letter invited only for submissions that advance, due one week after the review comments, answering reviewer questions on correctness, novelty and clarity. The call gives no length limit. Does not decide the outcome.

Venue: **ASIACRYPT** (Cryptography).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/asiacrypt-author-response/` | `~/.claude/skills/asiacrypt-author-response/` |
| Codex | `.agents/skills/asiacrypt-author-response/` | `~/.agents/skills/asiacrypt-author-response/` |
| Antigravity | `.agents/skills/asiacrypt-author-response/` | `~/.gemini/config/skills/asiacrypt-author-response/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/asiacrypt/skills/asiacrypt-author-response ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/asiacrypt/skills/asiacrypt-author-response ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/asiacrypt/skills/asiacrypt-author-response ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://asiacrypt.iacr.org/2026/callforpapers.php and to follow that page when they disagree.
