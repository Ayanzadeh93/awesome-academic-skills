# gd-review-process

Use when anticipating GD reviews: lightweight double-blind for papers, single-blind for posters, conflicts declared at submission, separate tracks that do not compete, confidential review with no generative AI for the PC. The call gives no review form. Does not predict scores.

Venue: **GD** (Graph drawing and network visualization).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/gd-review-process/` | `~/.claude/skills/gd-review-process/` |
| Codex | `.agents/skills/gd-review-process/` | `~/.agents/skills/gd-review-process/` |
| Antigravity | `.agents/skills/gd-review-process/` | `~/.gemini/config/skills/gd-review-process/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/gd/skills/gd-review-process ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/gd/skills/gd-review-process ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/gd/skills/gd-review-process ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://graphdrawing.github.io/gd2026/pages/cfp and to follow that page when they disagree.
