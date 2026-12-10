# icsa-related-work

Use when positioning an ICSA paper against software architecture literature under double-anonymous review: self-citation, concurrent and prior publication, the anti-plagiarism tool and what to compare against. Does not run the search.

Venue: **ICSA** (Software architecture).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/icsa-related-work/` | `~/.claude/skills/icsa-related-work/` |
| Codex | `.agents/skills/icsa-related-work/` | `~/.agents/skills/icsa-related-work/` |
| Antigravity | `.agents/skills/icsa-related-work/` | `~/.gemini/config/skills/icsa-related-work/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/icsa/skills/icsa-related-work ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/icsa/skills/icsa-related-work ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/icsa/skills/icsa-related-work ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://conf.researchr.org/track/icsa-2027/icsa-2027-papers and to follow that page when they disagree.
