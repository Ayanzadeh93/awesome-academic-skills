# icsa-reproducibility

Use when making an ICSA paper verifiable: the open-science expectation, the anonymised artifact draft at submission, the later artifact submission, and what to record for studies with people or models. Does not certify results or award badges.

Venue: **ICSA** (Software architecture).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/icsa-reproducibility/` | `~/.claude/skills/icsa-reproducibility/` |
| Codex | `.agents/skills/icsa-reproducibility/` | `~/.agents/skills/icsa-reproducibility/` |
| Antigravity | `.agents/skills/icsa-reproducibility/` | `~/.gemini/config/skills/icsa-reproducibility/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/icsa/skills/icsa-reproducibility ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/icsa/skills/icsa-reproducibility ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/icsa/skills/icsa-reproducibility ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://conf.researchr.org/track/icsa-2027/icsa-2027-papers and to follow that page when they disagree.
