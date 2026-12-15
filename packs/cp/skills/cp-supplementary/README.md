# cp-supplementary

Use when deciding what goes in the CP body, the clearly marked appendix of up to 6 pages (full) or 3 pages (short) that does not count toward the limit, and anonymised supplemental material. Gives a placement table. Does not allow an unmarked appendix to be uncounted.

Venue: **CP** (Constraint programming).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/cp-supplementary/` | `~/.claude/skills/cp-supplementary/` |
| Codex | `.agents/skills/cp-supplementary/` | `~/.agents/skills/cp-supplementary/` |
| Antigravity | `.agents/skills/cp-supplementary/` | `~/.gemini/config/skills/cp-supplementary/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/cp/skills/cp-supplementary ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/cp/skills/cp-supplementary ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/cp/skills/cp-supplementary ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://satlive.org/2026/01/20/cp26-cfp.html and to follow that page when they disagree.
