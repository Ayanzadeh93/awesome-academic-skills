# cp-author-response

Use when writing the single CP rebuttal (9 to 12 April in the 2026 cycle): triage reviews, answer with evidence from the submission, keep anonymity and avoid unallowed promises. Does not state a rebuttal length or whether new results are permitted, since the call does not give them.

Venue: **CP** (Constraint programming).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/cp-author-response/` | `~/.claude/skills/cp-author-response/` |
| Codex | `.agents/skills/cp-author-response/` | `~/.agents/skills/cp-author-response/` |
| Antigravity | `.agents/skills/cp-author-response/` | `~/.gemini/config/skills/cp-author-response/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/cp/skills/cp-author-response ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/cp/skills/cp-author-response ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/cp/skills/cp-author-response ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://satlive.org/2026/01/20/cp26-cfp.html and to follow that page when they disagree.
