# ecml-pkdd-oral

Use when preparing a talk for an accepted ECML PKDD paper: one claim for a mixed machine learning and data mining audience, the evidence slide, and likely questions. Does not state a slot length, which the programme sets.

Venue: **ECML PKDD** (Machine learning and knowledge discovery).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/ecml-pkdd-oral/` | `~/.claude/skills/ecml-pkdd-oral/` |
| Codex | `.agents/skills/ecml-pkdd-oral/` | `~/.agents/skills/ecml-pkdd-oral/` |
| Antigravity | `.agents/skills/ecml-pkdd-oral/` | `~/.gemini/config/skills/ecml-pkdd-oral/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/ecml-pkdd/skills/ecml-pkdd-oral ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/ecml-pkdd/skills/ecml-pkdd-oral ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/ecml-pkdd/skills/ecml-pkdd-oral ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://ecmlpkdd.org/2026/submissions-research-track/ and to follow that page when they disagree.
