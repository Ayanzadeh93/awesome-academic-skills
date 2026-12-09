# aied-experiments

Use when planning or auditing the evidence in an AIED paper: learning outcomes, study design, samples, offline evaluation of models, simulated students, and how reviewers read pedagogical grounding. Does not run anything or advise on ethics approval.

Venue: **AIED** (Artificial intelligence in education).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/aied-experiments/` | `~/.claude/skills/aied-experiments/` |
| Codex | `.agents/skills/aied-experiments/` | `~/.agents/skills/aied-experiments/` |
| Antigravity | `.agents/skills/aied-experiments/` | `~/.gemini/config/skills/aied-experiments/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/aied/skills/aied-experiments ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/aied/skills/aied-experiments ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/aied/skills/aied-experiments ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://aied-conference.com/2027/call-for-papers/main-track and to follow that page when they disagree.
