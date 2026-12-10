# icsa-poster

Use when designing a poster for ICSA, whether for the poster option the 2027 call offers to rejected papers with potential or for another track. One claim, one architecture figure and a spoken tour. Does not assume a board size, which the call does not state.

Venue: **ICSA** (Software architecture).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/icsa-poster/` | `~/.claude/skills/icsa-poster/` |
| Codex | `.agents/skills/icsa-poster/` | `~/.agents/skills/icsa-poster/` |
| Antigravity | `.agents/skills/icsa-poster/` | `~/.gemini/config/skills/icsa-poster/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/icsa/skills/icsa-poster ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/icsa/skills/icsa-poster ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/icsa/skills/icsa-poster ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://conf.researchr.org/track/icsa-2027/icsa-2027-papers and to follow that page when they disagree.
