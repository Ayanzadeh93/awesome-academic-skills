# usenix-atc-experiments

Use when designing and reporting USENIX ATC evaluations: sound experimental and statistical methods, no misleading benchmarks, disclosure of what is implemented, workloads and traces, and ethics and vulnerability disclosure for experiments with users or data. Does not run experiments.

Venue: **USENIX ATC** (Computer systems).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/usenix-atc-experiments/` | `~/.claude/skills/usenix-atc-experiments/` |
| Codex | `.agents/skills/usenix-atc-experiments/` | `~/.agents/skills/usenix-atc-experiments/` |
| Antigravity | `.agents/skills/usenix-atc-experiments/` | `~/.gemini/config/skills/usenix-atc-experiments/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/usenix-atc/skills/usenix-atc-experiments ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/usenix-atc/skills/usenix-atc-experiments ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/usenix-atc/skills/usenix-atc-experiments ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://www.usenix.org/conference/atc25/call-for-papers and to follow that page when they disagree.
