# ecml-pkdd-workflow

Use when scheduling an ECML PKDD project from idea to camera-ready, or turning last cycle's dates into a plan for the next one. Assigns owners and back-dates from the abstract and paper deadlines. Does not write sections.

Venue: **ECML PKDD** (Machine learning and knowledge discovery).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/ecml-pkdd-workflow/` | `~/.claude/skills/ecml-pkdd-workflow/` |
| Codex | `.agents/skills/ecml-pkdd-workflow/` | `~/.agents/skills/ecml-pkdd-workflow/` |
| Antigravity | `.agents/skills/ecml-pkdd-workflow/` | `~/.gemini/config/skills/ecml-pkdd-workflow/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/ecml-pkdd/skills/ecml-pkdd-workflow ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/ecml-pkdd/skills/ecml-pkdd-workflow ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/ecml-pkdd/skills/ecml-pkdd-workflow ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://ecmlpkdd.org/2026/submissions-research-track/ and to follow that page when they disagree.
