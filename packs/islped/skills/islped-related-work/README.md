# islped-related-work

Use when writing related work for an ISLPED submission under double-blind review: anonymous submission, comparison with prior low-power techniques at matched operating points and the conflict definitions that bear on author lists. Does not search the literature.

Venue: **ISLPED** (Low power electronics and design).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/islped-related-work/` | `~/.claude/skills/islped-related-work/` |
| Codex | `.agents/skills/islped-related-work/` | `~/.agents/skills/islped-related-work/` |
| Antigravity | `.agents/skills/islped-related-work/` | `~/.gemini/config/skills/islped-related-work/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/islped/skills/islped-related-work ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/islped/skills/islped-related-work ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/islped/skills/islped-related-work ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://islped.org/2026/call-for-papers/ and to follow that page when they disagree.
