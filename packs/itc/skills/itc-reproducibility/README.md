# itc-reproducibility

Use when documenting an ITC paper for repeatability: the 2026 and 2027 calls state no reproducibility, artifact or data-sharing requirement, so this skill lists what to record for test flows and what the calls do say about AI-focused appendices. Does not invent a policy.

Venue: **ITC** (Electronic test).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/itc-reproducibility/` | `~/.claude/skills/itc-reproducibility/` |
| Codex | `.agents/skills/itc-reproducibility/` | `~/.agents/skills/itc-reproducibility/` |
| Antigravity | `.agents/skills/itc-reproducibility/` | `~/.gemini/config/skills/itc-reproducibility/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/itc/skills/itc-reproducibility ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/itc/skills/itc-reproducibility ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/itc/skills/itc-reproducibility ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://www.itctestweek.org/wp-content/uploads/2026/10/ITC_2027_CFP_v2026Oct10.pdf and to follow that page when they disagree.
