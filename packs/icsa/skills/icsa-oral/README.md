# icsa-oral

Use when preparing an ICSA research talk: one architectural claim for an audience of researchers and practitioners, the evidence slide, a diagram of the architecture and likely questions about subjects and generality. Does not state a slot length, which the programme sets.

Venue: **ICSA** (Software architecture).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/icsa-oral/` | `~/.claude/skills/icsa-oral/` |
| Codex | `.agents/skills/icsa-oral/` | `~/.agents/skills/icsa-oral/` |
| Antigravity | `.agents/skills/icsa-oral/` | `~/.gemini/config/skills/icsa-oral/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/icsa/skills/icsa-oral ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/icsa/skills/icsa-oral ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/icsa/skills/icsa-oral ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://conf.researchr.org/track/icsa-2027/icsa-2027-papers and to follow that page when they disagree.
