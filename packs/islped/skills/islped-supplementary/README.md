# islped-supplementary

Use when deciding what extra material accompanies an ISLPED paper: the 2026 call allows 6 pages plus one page of references only and describes no supplementary upload, so the paper must stand alone. Does not trim the paper.

Venue: **ISLPED** (Low power electronics and design).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/islped-supplementary/` | `~/.claude/skills/islped-supplementary/` |
| Codex | `.agents/skills/islped-supplementary/` | `~/.agents/skills/islped-supplementary/` |
| Antigravity | `.agents/skills/islped-supplementary/` | `~/.gemini/config/skills/islped-supplementary/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/islped/skills/islped-supplementary ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/islped/skills/islped-supplementary ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/islped/skills/islped-supplementary ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://islped.org/2026/call-for-papers/ and to follow that page when they disagree.
