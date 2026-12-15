# ijcar-related-work

Use when positioning an IJCAR paper: the page asks for original research and states no overlap or dual-submission policy, so this lists what to confirm and how to relate work across CADE, FroCoS and TABLEAUX. Does not choose citations.

Venue: **IJCAR** (Automated reasoning).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/ijcar-related-work/` | `~/.claude/skills/ijcar-related-work/` |
| Codex | `.agents/skills/ijcar-related-work/` | `~/.agents/skills/ijcar-related-work/` |
| Antigravity | `.agents/skills/ijcar-related-work/` | `~/.gemini/config/skills/ijcar-related-work/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/ijcar/skills/ijcar-related-work ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/ijcar/skills/ijcar-related-work ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/ijcar/skills/ijcar-related-work ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://tableaux-conf.github.io/web/ijcar-2026 and to follow that page when they disagree.
