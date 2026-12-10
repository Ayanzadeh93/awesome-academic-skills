# icer-related-work

Use when writing the prior-work and theory section of an ICER paper, which the first review criterion judges: grounding, theory, replication, anonymity when citing yourself, and overlap with your own earlier work. Does not run the literature search.

Venue: **ICER** (Computing education research).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/icer-related-work/` | `~/.claude/skills/icer-related-work/` |
| Codex | `.agents/skills/icer-related-work/` | `~/.agents/skills/icer-related-work/` |
| Antigravity | `.agents/skills/icer-related-work/` | `~/.gemini/config/skills/icer-related-work/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/icer/skills/icer-related-work ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/icer/skills/icer-related-work ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/icer/skills/icer-related-work ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://icer2026.acm.org/track/icer-2026-papers and to follow that page when they disagree.
