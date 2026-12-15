# iswc-experiments

Use when designing and reporting ISWC evidence: reviewers score technical soundness and rigor and reproducibility including evaluation, so claims need matched evidence, assumptions and limits. Lists what to report. These are the 2024 rules. Does not run experiments.

Venue: **ISWC** (Semantic Web and knowledge graphs).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/iswc-experiments/` | `~/.claude/skills/iswc-experiments/` |
| Codex | `.agents/skills/iswc-experiments/` | `~/.agents/skills/iswc-experiments/` |
| Antigravity | `.agents/skills/iswc-experiments/` | `~/.gemini/config/skills/iswc-experiments/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/iswc/skills/iswc-experiments ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/iswc/skills/iswc-experiments ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/iswc/skills/iswc-experiments ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://iswc.umbc.edu/call-for-research-track-papers/ and to follow that page when they disagree.
