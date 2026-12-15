# usenix-atc-oral

Use when preparing a USENIX ATC talk: 20 minutes in total with 15 recommended for the talk, one author presenting in person, 16:9 slides saved locally, no laptop provided and the slide PDF emailed afterward. Does not write the talk.

Venue: **USENIX ATC** (Computer systems).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/usenix-atc-oral/` | `~/.claude/skills/usenix-atc-oral/` |
| Codex | `.agents/skills/usenix-atc-oral/` | `~/.agents/skills/usenix-atc-oral/` |
| Antigravity | `.agents/skills/usenix-atc-oral/` | `~/.gemini/config/skills/usenix-atc-oral/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/usenix-atc/skills/usenix-atc-oral ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/usenix-atc/skills/usenix-atc-oral ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/usenix-atc/skills/usenix-atc-oral ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://www.usenix.org/conference/atc25/call-for-papers and to follow that page when they disagree.
