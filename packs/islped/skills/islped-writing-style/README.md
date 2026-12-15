# islped-writing-style

Use when writing an ISLPED paper: a 6-page double-column ACM paper plus one page of references, a power or energy claim backed by measurement or credible modeling, and a framing suited to circuits, architecture, EDA or systems reviewers. Does not rewrite the paper.

Venue: **ISLPED** (Low power electronics and design).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/islped-writing-style/` | `~/.claude/skills/islped-writing-style/` |
| Codex | `.agents/skills/islped-writing-style/` | `~/.agents/skills/islped-writing-style/` |
| Antigravity | `.agents/skills/islped-writing-style/` | `~/.gemini/config/skills/islped-writing-style/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/islped/skills/islped-writing-style ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/islped/skills/islped-writing-style ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/islped/skills/islped-writing-style ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://islped.org/2026/call-for-papers/ and to follow that page when they disagree.
