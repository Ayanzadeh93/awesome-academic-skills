# mswim-reproducibility

Use when making an MSWiM evaluation repeatable: the call describes no reproducibility, artifact or data policy, so this skill lists what to record for simulations and measurements and tells you where to look for a policy. Does not invent a rule.

Venue: **MSWiM** (Wireless and mobile systems).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/mswim-reproducibility/` | `~/.claude/skills/mswim-reproducibility/` |
| Codex | `.agents/skills/mswim-reproducibility/` | `~/.agents/skills/mswim-reproducibility/` |
| Antigravity | `.agents/skills/mswim-reproducibility/` | `~/.gemini/config/skills/mswim-reproducibility/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/mswim/skills/mswim-reproducibility ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/mswim/skills/mswim-reproducibility ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/mswim/skills/mswim-reproducibility ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://easychair.org/cfp/MSWIM-2026 and to follow that page when they disagree.
