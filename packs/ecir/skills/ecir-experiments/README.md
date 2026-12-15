# ecir-experiments

Use when planning or auditing experiments for an ECIR paper: test collections, baselines, tuning budgets, metrics and significance tests, user studies and the evaluation criteria the replicability and resource calls publish. Does not run anything.

Venue: **ECIR** (Information retrieval).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/ecir-experiments/` | `~/.claude/skills/ecir-experiments/` |
| Codex | `.agents/skills/ecir-experiments/` | `~/.agents/skills/ecir-experiments/` |
| Antigravity | `.agents/skills/ecir-experiments/` | `~/.gemini/config/skills/ecir-experiments/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/ecir/skills/ecir-experiments ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/ecir/skills/ecir-experiments ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/ecir/skills/ecir-experiments ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://www.ecir2027.co.uk/call-for-full-papers and to follow that page when they disagree.
