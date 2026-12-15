# disc-experiments

Use when a DISC paper includes experimental evaluation of a distributed algorithm or system, a topic the 2026 call lists: environment, workload, faults, baselines, repetitions and honest claims. The call sets no protocol, so this is advice. Does not run the experiments.

Venue: **DISC** (Distributed computing).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/disc-experiments/` | `~/.claude/skills/disc-experiments/` |
| Codex | `.agents/skills/disc-experiments/` | `~/.agents/skills/disc-experiments/` |
| Antigravity | `.agents/skills/disc-experiments/` | `~/.gemini/config/skills/disc-experiments/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/disc/skills/disc-experiments ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/disc/skills/disc-experiments ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/disc/skills/disc-experiments ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://www.disc-conference.org/wp/disc2026/call-for-papers/ and to follow that page when they disagree.
