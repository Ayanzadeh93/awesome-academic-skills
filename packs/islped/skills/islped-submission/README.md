# islped-submission

Use when auditing the final ISLPED PDF: ACM conference template on US Letter, up to 6 double-column pages plus one page of references only, double-blind anonymity, an abstract registration and the conflict list. Reports blockers. Does not edit the paper.

Venue: **ISLPED** (Low power electronics and design).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/islped-submission/` | `~/.claude/skills/islped-submission/` |
| Codex | `.agents/skills/islped-submission/` | `~/.agents/skills/islped-submission/` |
| Antigravity | `.agents/skills/islped-submission/` | `~/.gemini/config/skills/islped-submission/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/islped/skills/islped-submission ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/islped/skills/islped-submission ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/islped/skills/islped-submission ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://islped.org/2026/call-for-papers/ and to follow that page when they disagree.
