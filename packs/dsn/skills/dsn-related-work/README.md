# dsn-related-work

Use when writing related work for a DSN submission under double-blind rules: citing your own work in the third person without omitting it, how to cite a concurrent submission, anonymous references, and arXiv postings with a different title. Does not search the literature.

Venue: **DSN** (Dependable and secure systems).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/dsn-related-work/` | `~/.claude/skills/dsn-related-work/` |
| Codex | `.agents/skills/dsn-related-work/` | `~/.agents/skills/dsn-related-work/` |
| Antigravity | `.agents/skills/dsn-related-work/` | `~/.gemini/config/skills/dsn-related-work/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/dsn/skills/dsn-related-work ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/dsn/skills/dsn-related-work ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/dsn/skills/dsn-related-work ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://dsn2027-berlin.github.io/call-for-contributions/ and to follow that page when they disagree.
