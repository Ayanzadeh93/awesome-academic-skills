# dsn-author-response

Use when answering DSN reviews: a rebuttal strictly limited to 750 words, text only, plus a revised paper with one extra page, no more than 30 percent new content, and changes marked and described. Dates for 2027 included. Does not decide the outcome.

Venue: **DSN** (Dependable and secure systems).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/dsn-author-response/` | `~/.claude/skills/dsn-author-response/` |
| Codex | `.agents/skills/dsn-author-response/` | `~/.agents/skills/dsn-author-response/` |
| Antigravity | `.agents/skills/dsn-author-response/` | `~/.gemini/config/skills/dsn-author-response/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/dsn/skills/dsn-author-response ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/dsn/skills/dsn-author-response ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/dsn/skills/dsn-author-response ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://dsn2027-berlin.github.io/call-for-contributions/ and to follow that page when they disagree.
