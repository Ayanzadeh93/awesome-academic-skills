# ijcar-topic-selection

Use when deciding whether work fits IJCAR, the joint conference on automated reasoning formed from CADE, FroCoS and TABLEAUX: automated or interactive logical reasoning, with research papers and system descriptions. Reports fit. Does not judge quality.

Venue: **IJCAR** (Automated reasoning).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/ijcar-topic-selection/` | `~/.claude/skills/ijcar-topic-selection/` |
| Codex | `.agents/skills/ijcar-topic-selection/` | `~/.agents/skills/ijcar-topic-selection/` |
| Antigravity | `.agents/skills/ijcar-topic-selection/` | `~/.gemini/config/skills/ijcar-topic-selection/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/ijcar/skills/ijcar-topic-selection ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/ijcar/skills/ijcar-topic-selection ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/ijcar/skills/ijcar-topic-selection ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://tableaux-conf.github.io/web/ijcar-2026 and to follow that page when they disagree.
