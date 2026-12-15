# ecml-pkdd-writing-style

Use when writing or tightening ECML PKDD prose inside 16 pages that include references: contribution framing for ML and data mining readers, anonymous self-reference, the Generative AI declaration, and trimming. Does not check the template.

Venue: **ECML PKDD** (Machine learning and knowledge discovery).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/ecml-pkdd-writing-style/` | `~/.claude/skills/ecml-pkdd-writing-style/` |
| Codex | `.agents/skills/ecml-pkdd-writing-style/` | `~/.agents/skills/ecml-pkdd-writing-style/` |
| Antigravity | `.agents/skills/ecml-pkdd-writing-style/` | `~/.gemini/config/skills/ecml-pkdd-writing-style/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/ecml-pkdd/skills/ecml-pkdd-writing-style ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/ecml-pkdd/skills/ecml-pkdd-writing-style ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/ecml-pkdd/skills/ecml-pkdd-writing-style ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://ecmlpkdd.org/2026/submissions-research-track/ and to follow that page when they disagree.
