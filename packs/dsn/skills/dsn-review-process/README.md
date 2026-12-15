# dsn-review-process

Use when anticipating DSN reviews: double-blind review with outside referees, early rejection, the rebuttal and revision rounds, shepherding, the withdrawal rule, confidentiality, the conflict policy and the best paper process. The call gives no review form. Does not predict scores.

Venue: **DSN** (Dependable and secure systems).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/dsn-review-process/` | `~/.claude/skills/dsn-review-process/` |
| Codex | `.agents/skills/dsn-review-process/` | `~/.agents/skills/dsn-review-process/` |
| Antigravity | `.agents/skills/dsn-review-process/` | `~/.gemini/config/skills/dsn-review-process/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/dsn/skills/dsn-review-process ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/dsn/skills/dsn-review-process ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/dsn/skills/dsn-review-process ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://dsn2027-berlin.github.io/call-for-contributions/ and to follow that page when they disagree.
