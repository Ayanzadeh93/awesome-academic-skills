# icst-author-response

Use when you receive a major revision decision at ICST 2027 and must write the revised paper, the marked-changes version and the Author Response document within about five weeks. Covers triage and structure. Does not invent a length limit or accept new contributions.

Venue: **ICST** (Software testing, verification and validation).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/icst-author-response/` | `~/.claude/skills/icst-author-response/` |
| Codex | `.agents/skills/icst-author-response/` | `~/.agents/skills/icst-author-response/` |
| Antigravity | `.agents/skills/icst-author-response/` | `~/.gemini/config/skills/icst-author-response/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/icst/skills/icst-author-response ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/icst/skills/icst-author-response ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/icst/skills/icst-author-response ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://conf.researchr.org/track/icst-2027/icst-2027-research-papers and to follow that page when they disagree.
