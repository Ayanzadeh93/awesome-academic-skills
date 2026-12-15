# gd-related-work

Use when writing related work for a GD paper: positioning against drawing algorithms, bounds and visualization studies, naming all authors rather than et al., third-person self-citation, and prior publication limits. Based on the 2026 call. Does not search the literature.

Venue: **GD** (Graph drawing and network visualization).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/gd-related-work/` | `~/.claude/skills/gd-related-work/` |
| Codex | `.agents/skills/gd-related-work/` | `~/.agents/skills/gd-related-work/` |
| Antigravity | `.agents/skills/gd-related-work/` | `~/.gemini/config/skills/gd-related-work/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/gd/skills/gd-related-work ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/gd/skills/gd-related-work ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/gd/skills/gd-related-work ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://graphdrawing.github.io/gd2026/pages/cfp and to follow that page when they disagree.
