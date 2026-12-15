# sdm-experiments

Use when designing and reporting SDM experiments: the call states no evaluation rules except that LLM-based methods or LLM comparisons need enough detail for transparency and reproducibility. Lists what to report in eight pages. Does not run experiments.

Venue: **SDM** (Data mining).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/sdm-experiments/` | `~/.claude/skills/sdm-experiments/` |
| Codex | `.agents/skills/sdm-experiments/` | `~/.agents/skills/sdm-experiments/` |
| Antigravity | `.agents/skills/sdm-experiments/` | `~/.gemini/config/skills/sdm-experiments/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/sdm/skills/sdm-experiments ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/sdm/skills/sdm-experiments ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/sdm/skills/sdm-experiments ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://lists.tu-clausthal.de/pipermail/ifi-ci-event/Week-of-Mon-20260330/009649.html and to follow that page when they disagree.
