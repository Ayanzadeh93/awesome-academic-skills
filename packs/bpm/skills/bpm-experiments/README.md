# bpm-experiments

Use when designing or auditing the evaluation of a BPM paper: the Engineering track's rigorous and reproducible empirical evaluation with threats to validity, Foundations papers where empirical evaluation is optional, and Management studies with their own methods. Does not run studies.

Venue: **BPM** (Business process management).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/bpm-experiments/` | `~/.claude/skills/bpm-experiments/` |
| Codex | `.agents/skills/bpm-experiments/` | `~/.agents/skills/bpm-experiments/` |
| Antigravity | `.agents/skills/bpm-experiments/` | `~/.gemini/config/skills/bpm-experiments/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/bpm/skills/bpm-experiments ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/bpm/skills/bpm-experiments ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/bpm/skills/bpm-experiments ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://www.yorku.ca/events/bpm2026/calls/call-for-research-papers/ and to follow that page when they disagree.
