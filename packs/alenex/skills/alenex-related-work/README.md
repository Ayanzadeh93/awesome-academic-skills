# alenex-related-work

Use when positioning an ALENEX paper: a clear comparison with related work early in the body, anonymous third-person self-citation, prior-result rules for earlier conference and journal versions, and baselines that reviewers can verify. Does not choose citations.

Venue: **ALENEX** (Algorithm engineering).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/alenex-related-work/` | `~/.claude/skills/alenex-related-work/` |
| Codex | `.agents/skills/alenex-related-work/` | `~/.agents/skills/alenex-related-work/` |
| Antigravity | `.agents/skills/alenex-related-work/` | `~/.gemini/config/skills/alenex-related-work/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/alenex/skills/alenex-related-work ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/alenex/skills/alenex-related-work ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/alenex/skills/alenex-related-work ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://easychair.org/cfp/ALENEX26 and to follow that page when they disagree.
