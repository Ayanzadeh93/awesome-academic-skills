# dsn-experiments

Use when designing or reporting DSN experiments: fault injection, attack evaluation, dependability measurement or field-data analysis, with enough detail for reproducibility as the call requires, an ethics statement where needed, and AI-use disclosure for generated data. Does not run experiments.

Venue: **DSN** (Dependable and secure systems).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/dsn-experiments/` | `~/.claude/skills/dsn-experiments/` |
| Codex | `.agents/skills/dsn-experiments/` | `~/.agents/skills/dsn-experiments/` |
| Antigravity | `.agents/skills/dsn-experiments/` | `~/.gemini/config/skills/dsn-experiments/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/dsn/skills/dsn-experiments ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/dsn/skills/dsn-experiments ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/dsn/skills/dsn-experiments ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://dsn2027-berlin.github.io/call-for-contributions/ and to follow that page when they disagree.
