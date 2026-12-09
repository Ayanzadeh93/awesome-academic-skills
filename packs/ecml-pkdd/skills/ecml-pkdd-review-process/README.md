# ecml-pkdd-review-process

Use when you want to know how ECML PKDD judges papers: double-blind rules, who sees what, reviewer count, criteria by track, reviewer duties, and what the call does not say about rebuttal. Explains from the call. Does not predict a decision.

Venue: **ECML PKDD** (Machine learning and knowledge discovery).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/ecml-pkdd-review-process/` | `~/.claude/skills/ecml-pkdd-review-process/` |
| Codex | `.agents/skills/ecml-pkdd-review-process/` | `~/.agents/skills/ecml-pkdd-review-process/` |
| Antigravity | `.agents/skills/ecml-pkdd-review-process/` | `~/.gemini/config/skills/ecml-pkdd-review-process/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/ecml-pkdd/skills/ecml-pkdd-review-process ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/ecml-pkdd/skills/ecml-pkdd-review-process ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/ecml-pkdd/skills/ecml-pkdd-review-process ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://ecmlpkdd.org/2026/submissions-research-track/ and to follow that page when they disagree.
