# icsa-artifact

Use when preparing an artifact for the ICSA 2027 Artifacts Evaluation track: ROR, ORO, ROR-R and RER badges, single-anonymous review, registration at the NFDI4CS site, a 72-hour clarification window and archive choices. Does not promise a badge.

Venue: **ICSA** (Software architecture).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/icsa-artifact/` | `~/.claude/skills/icsa-artifact/` |
| Codex | `.agents/skills/icsa-artifact/` | `~/.agents/skills/icsa-artifact/` |
| Antigravity | `.agents/skills/icsa-artifact/` | `~/.gemini/config/skills/icsa-artifact/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/icsa/skills/icsa-artifact ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/icsa/skills/icsa-artifact ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/icsa/skills/icsa-artifact ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://conf.researchr.org/track/icsa-2027/icsa-2027-papers and to follow that page when they disagree.
