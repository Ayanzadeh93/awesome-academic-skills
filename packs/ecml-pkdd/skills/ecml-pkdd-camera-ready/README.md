# ecml-pkdd-camera-ready

Use when preparing an accepted ECML PKDD paper for Springer LNCS: restoring authors, fixed author list, AI declaration, registration and in-person presentation. Does not submit files or set the final page limit.

Venue: **ECML PKDD** (Machine learning and knowledge discovery).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/ecml-pkdd-camera-ready/` | `~/.claude/skills/ecml-pkdd-camera-ready/` |
| Codex | `.agents/skills/ecml-pkdd-camera-ready/` | `~/.agents/skills/ecml-pkdd-camera-ready/` |
| Antigravity | `.agents/skills/ecml-pkdd-camera-ready/` | `~/.gemini/config/skills/ecml-pkdd-camera-ready/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/ecml-pkdd/skills/ecml-pkdd-camera-ready ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/ecml-pkdd/skills/ecml-pkdd-camera-ready ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/ecml-pkdd/skills/ecml-pkdd-camera-ready ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://ecmlpkdd.org/2026/submissions-research-track/ and to follow that page when they disagree.
