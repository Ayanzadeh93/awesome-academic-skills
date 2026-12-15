# soups-review-process

Use when anticipating SOUPS reviews: anonymous review, scientific-quality judging, early rejection after substantially negative initial reviews, the conflict-of-interest definition with its two-year windows, ethics grounds for rejection and scope decided by the chairs. Does not predict outcomes.

Venue: **SOUPS** (Usable privacy and security).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/soups-review-process/` | `~/.claude/skills/soups-review-process/` |
| Codex | `.agents/skills/soups-review-process/` | `~/.agents/skills/soups-review-process/` |
| Antigravity | `.agents/skills/soups-review-process/` | `~/.gemini/config/skills/soups-review-process/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/soups/skills/soups-review-process ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/soups/skills/soups-review-process ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/soups/skills/soups-review-process ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://www.usenix.org/conference/soups2025/call-for-papers and to follow that page when they disagree.
