# itc-topic-selection

Use when deciding whether work fits ITC, the IEEE International Test Conference, which topic and track to name, and whether it is a regular paper, a short industrial practice paper or a poster. Based on the 2027 call and the 2026 call. Does not judge correctness.

Venue: **ITC** (Electronic test).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/itc-topic-selection/` | `~/.claude/skills/itc-topic-selection/` |
| Codex | `.agents/skills/itc-topic-selection/` | `~/.agents/skills/itc-topic-selection/` |
| Antigravity | `.agents/skills/itc-topic-selection/` | `~/.gemini/config/skills/itc-topic-selection/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/itc/skills/itc-topic-selection ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/itc/skills/itc-topic-selection ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/itc/skills/itc-topic-selection ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://www.itctestweek.org/wp-content/uploads/2026/10/ITC_2027_CFP_v2026Oct10.pdf and to follow that page when they disagree.
