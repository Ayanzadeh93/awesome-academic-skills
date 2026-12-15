# cgo-experiments

Use when designing or auditing the evaluation of a CGO paper: benchmarks, baselines with flags, hardware, repeated measurements, compile-time cost, and the tool-paper requirements for a benchmark repository and functional artifact. Does not run experiments.

Venue: **CGO** (Code generation and optimization).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/cgo-experiments/` | `~/.claude/skills/cgo-experiments/` |
| Codex | `.agents/skills/cgo-experiments/` | `~/.agents/skills/cgo-experiments/` |
| Antigravity | `.agents/skills/cgo-experiments/` | `~/.gemini/config/skills/cgo-experiments/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/cgo/skills/cgo-experiments ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/cgo/skills/cgo-experiments ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/cgo/skills/cgo-experiments ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://2027.cgo.org/track/cgo-2027-papers and to follow that page when they disagree.
