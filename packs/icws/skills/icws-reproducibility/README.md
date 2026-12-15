# icws-reproducibility

Use when making an ICWS paper reproducible: the optional artifact materials uploaded with the submission, the PDF that describes them, anonymization of repositories, and what the artifact document must contain. Does not run the artifact.

Venue: **ICWS** (Web and service computing).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/icws-reproducibility/` | `~/.claude/skills/icws-reproducibility/` |
| Codex | `.agents/skills/icws-reproducibility/` | `~/.agents/skills/icws-reproducibility/` |
| Antigravity | `.agents/skills/icws-reproducibility/` | `~/.gemini/config/skills/icws-reproducibility/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/icws/skills/icws-reproducibility ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/icws/skills/icws-reproducibility ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/icws/skills/icws-reproducibility ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://services.conferences.computer.org/2026/icws/icws-call-for-papers/ and to follow that page when they disagree.
