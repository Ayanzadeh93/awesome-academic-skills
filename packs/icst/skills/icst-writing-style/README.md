# icst-writing-style

Use when writing or tightening an ICST paper in 10 pages of IEEE two-column format with 2 extra pages of references: a clear fault or property, concrete subjects, third-person self-citation, and the generative AI disclosure. Does not check the template.

Venue: **ICST** (Software testing, verification and validation).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/icst-writing-style/` | `~/.claude/skills/icst-writing-style/` |
| Codex | `.agents/skills/icst-writing-style/` | `~/.agents/skills/icst-writing-style/` |
| Antigravity | `.agents/skills/icst-writing-style/` | `~/.gemini/config/skills/icst-writing-style/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/icst/skills/icst-writing-style ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/icst/skills/icst-writing-style ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/icst/skills/icst-writing-style ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://conf.researchr.org/track/icst-2027/icst-2027-research-papers and to follow that page when they disagree.
