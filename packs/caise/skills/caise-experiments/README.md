# caise-experiments

Use when designing or auditing the evaluation of a CAiSE paper by type: controlled lab evaluation for technology-oriented papers, real-world evaluation for method-oriented papers, argumentation for conceptual papers and sound method for empirical papers. Does not run studies.

Venue: **CAiSE** (Information systems engineering).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/caise-experiments/` | `~/.claude/skills/caise-experiments/` |
| Codex | `.agents/skills/caise-experiments/` | `~/.agents/skills/caise-experiments/` |
| Antigravity | `.agents/skills/caise-experiments/` | `~/.gemini/config/skills/caise-experiments/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/caise/skills/caise-experiments ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/caise/skills/caise-experiments ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/caise/skills/caise-experiments ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://caise2027seville.org/calls/papers/ and to follow that page when they disagree.
