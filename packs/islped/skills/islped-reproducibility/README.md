# islped-reproducibility

Use when making an ISLPED paper reproducible: the 2026 call states no reproducibility or artifact requirement, so this skill lists what to document for circuits, EDA flows and accelerators and what the design contest requires. Does not invent a policy.

Venue: **ISLPED** (Low power electronics and design).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/islped-reproducibility/` | `~/.claude/skills/islped-reproducibility/` |
| Codex | `.agents/skills/islped-reproducibility/` | `~/.agents/skills/islped-reproducibility/` |
| Antigravity | `.agents/skills/islped-reproducibility/` | `~/.gemini/config/skills/islped-reproducibility/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/islped/skills/islped-reproducibility ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/islped/skills/islped-reproducibility ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/islped/skills/islped-reproducibility ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://islped.org/2026/call-for-papers/ and to follow that page when they disagree.
