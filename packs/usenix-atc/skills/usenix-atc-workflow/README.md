# usenix-atc-workflow

Use when planning a USENIX ATC submission backward from the call: abstract registration a week before the paper, early rejection, a three-day response window, conditional acceptance with a shepherd and an optional artifact evaluation after notification. Does not set this year's dates.

Venue: **USENIX ATC** (Computer systems).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/usenix-atc-workflow/` | `~/.claude/skills/usenix-atc-workflow/` |
| Codex | `.agents/skills/usenix-atc-workflow/` | `~/.agents/skills/usenix-atc-workflow/` |
| Antigravity | `.agents/skills/usenix-atc-workflow/` | `~/.gemini/config/skills/usenix-atc-workflow/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/usenix-atc/skills/usenix-atc-workflow ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/usenix-atc/skills/usenix-atc-workflow ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/usenix-atc/skills/usenix-atc-workflow ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://www.usenix.org/conference/atc25/call-for-papers and to follow that page when they disagree.
