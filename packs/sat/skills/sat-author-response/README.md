# sat-author-response

Use when writing the SAT rebuttal (13 to 18 April in the 2026 cycle): triage reviews, answer with evidence from the submission and supplement, and avoid promises that the call does not allow. Does not state a rebuttal length or format, which the call does not give.

Venue: **SAT** (Satisfiability).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/sat-author-response/` | `~/.claude/skills/sat-author-response/` |
| Codex | `.agents/skills/sat-author-response/` | `~/.agents/skills/sat-author-response/` |
| Antigravity | `.agents/skills/sat-author-response/` | `~/.gemini/config/skills/sat-author-response/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/sat/skills/sat-author-response ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/sat/skills/sat-author-response ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/sat/skills/sat-author-response ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://satisfiability.org/SAT26/pages/cfp and to follow that page when they disagree.
