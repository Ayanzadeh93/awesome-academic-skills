# bpm-submission

Use when auditing the final BPM PDF and EasyChair entry: LNCS format, 16 pages including references and appendices, double-blind text and PDF metadata, one track, the data availability link and the student-paper mark. Reports blockers. Does not edit the paper.

Venue: **BPM** (Business process management).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/bpm-submission/` | `~/.claude/skills/bpm-submission/` |
| Codex | `.agents/skills/bpm-submission/` | `~/.agents/skills/bpm-submission/` |
| Antigravity | `.agents/skills/bpm-submission/` | `~/.gemini/config/skills/bpm-submission/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/bpm/skills/bpm-submission ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/bpm/skills/bpm-submission ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/bpm/skills/bpm-submission ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://www.yorku.ca/events/bpm2026/calls/call-for-research-papers/ and to follow that page when they disagree.
