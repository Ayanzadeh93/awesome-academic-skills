# icws-artifact

Use when preparing the optional ICWS research artifacts: the compressed file uploaded in the EasyChair artifact field, the PDF description with links, user guide and environment, anonymization, and the absence of badges or a separate evaluation round in the call. Does not run the artifact.

Venue: **ICWS** (Web and service computing).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/icws-artifact/` | `~/.claude/skills/icws-artifact/` |
| Codex | `.agents/skills/icws-artifact/` | `~/.agents/skills/icws-artifact/` |
| Antigravity | `.agents/skills/icws-artifact/` | `~/.gemini/config/skills/icws-artifact/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/icws/skills/icws-artifact ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/icws/skills/icws-artifact ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/icws/skills/icws-artifact ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://services.conferences.computer.org/2026/icws/icws-call-for-papers/ and to follow that page when they disagree.
