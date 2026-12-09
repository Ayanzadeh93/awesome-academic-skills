# ecml-pkdd-topic-selection

Use when judging whether a paper belongs in the ECML PKDD Research track, Applied Data Science track, journal track or PhD Forum, or whether NeurIPS, ICML, KDD, ECAI or a journal is the better home. Tests fit against the call. Does not draft the paper.

Venue: **ECML PKDD** (Machine learning and knowledge discovery).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/ecml-pkdd-topic-selection/` | `~/.claude/skills/ecml-pkdd-topic-selection/` |
| Codex | `.agents/skills/ecml-pkdd-topic-selection/` | `~/.agents/skills/ecml-pkdd-topic-selection/` |
| Antigravity | `.agents/skills/ecml-pkdd-topic-selection/` | `~/.gemini/config/skills/ecml-pkdd-topic-selection/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/ecml-pkdd/skills/ecml-pkdd-topic-selection ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/ecml-pkdd/skills/ecml-pkdd-topic-selection ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/ecml-pkdd/skills/ecml-pkdd-topic-selection ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://ecmlpkdd.org/2026/submissions-research-track/ and to follow that page when they disagree.
