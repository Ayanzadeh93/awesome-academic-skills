# ecml-pkdd-author-response

Use when reviews arrive on an ECML PKDD submission and you need to know what response, if any, the call allows, or to plan the camera-ready changes and, for the journal track, the revision. Does not invent a rebuttal channel.

Venue: **ECML PKDD** (Machine learning and knowledge discovery).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/ecml-pkdd-author-response/` | `~/.claude/skills/ecml-pkdd-author-response/` |
| Codex | `.agents/skills/ecml-pkdd-author-response/` | `~/.agents/skills/ecml-pkdd-author-response/` |
| Antigravity | `.agents/skills/ecml-pkdd-author-response/` | `~/.gemini/config/skills/ecml-pkdd-author-response/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/ecml-pkdd/skills/ecml-pkdd-author-response ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/ecml-pkdd/skills/ecml-pkdd-author-response ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/ecml-pkdd/skills/ecml-pkdd-author-response ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://ecmlpkdd.org/2026/submissions-research-track/ and to follow that page when they disagree.
