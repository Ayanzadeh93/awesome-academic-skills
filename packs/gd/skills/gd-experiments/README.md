# gd-experiments

Use when a GD paper rests on experiments or a user study, mostly Track 2: benchmarks, layout quality metrics, tools, cognitive studies, the user-study ethics declaration and honest claims. The call sets no protocol, so this is advice. Does not run the study.

Venue: **GD** (Graph drawing and network visualization).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/gd-experiments/` | `~/.claude/skills/gd-experiments/` |
| Codex | `.agents/skills/gd-experiments/` | `~/.agents/skills/gd-experiments/` |
| Antigravity | `.agents/skills/gd-experiments/` | `~/.gemini/config/skills/gd-experiments/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/gd/skills/gd-experiments ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/gd/skills/gd-experiments ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/gd/skills/gd-experiments ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://graphdrawing.github.io/gd2026/pages/cfp and to follow that page when they disagree.
