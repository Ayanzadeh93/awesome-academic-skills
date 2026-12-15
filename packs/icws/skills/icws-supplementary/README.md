# icws-supplementary

Use when deciding what extra material accompanies an ICWS paper: the page ranges include appendices, the only extra upload is the optional anonymized artifact document, and reviewers' reading of it is not stated. Does not trim the paper.

Venue: **ICWS** (Web and service computing).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/icws-supplementary/` | `~/.claude/skills/icws-supplementary/` |
| Codex | `.agents/skills/icws-supplementary/` | `~/.agents/skills/icws-supplementary/` |
| Antigravity | `.agents/skills/icws-supplementary/` | `~/.gemini/config/skills/icws-supplementary/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/icws/skills/icws-supplementary ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/icws/skills/icws-supplementary ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/icws/skills/icws-supplementary ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://services.conferences.computer.org/2026/icws/icws-call-for-papers/ and to follow that page when they disagree.
