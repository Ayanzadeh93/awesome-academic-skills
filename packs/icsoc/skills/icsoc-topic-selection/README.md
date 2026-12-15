# icsoc-topic-selection

Use when deciding whether work fits ICSOC, the International Conference on Service-Oriented Computing, which of its four focus areas to choose and whether it belongs in the research, industry, demos and resources or PhD symposium track. Based on the 2026 calls. Does not judge correctness.

Venue: **ICSOC** (Service-oriented computing).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/icsoc-topic-selection/` | `~/.claude/skills/icsoc-topic-selection/` |
| Codex | `.agents/skills/icsoc-topic-selection/` | `~/.agents/skills/icsoc-topic-selection/` |
| Antigravity | `.agents/skills/icsoc-topic-selection/` | `~/.gemini/config/skills/icsoc-topic-selection/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/icsoc/skills/icsoc-topic-selection ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/icsoc/skills/icsoc-topic-selection ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/icsoc/skills/icsoc-topic-selection ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://icsoc2026.it.p.lodz.pl/call-research-papers.html and to follow that page when they disagree.
