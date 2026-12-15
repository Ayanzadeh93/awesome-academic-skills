# usenix-atc-poster

Use when preparing a USENIX ATC poster: accepted-paper authors may present a poster at the evening session by filling a request form, the 2025 session was on 8 July, and the poster instruction page was not read. Says what is and is not stated. Does not design the poster.

Venue: **USENIX ATC** (Computer systems).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/usenix-atc-poster/` | `~/.claude/skills/usenix-atc-poster/` |
| Codex | `.agents/skills/usenix-atc-poster/` | `~/.agents/skills/usenix-atc-poster/` |
| Antigravity | `.agents/skills/usenix-atc-poster/` | `~/.gemini/config/skills/usenix-atc-poster/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/usenix-atc/skills/usenix-atc-poster ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/usenix-atc/skills/usenix-atc-poster ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/usenix-atc/skills/usenix-atc-poster ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://www.usenix.org/conference/atc25/call-for-papers and to follow that page when they disagree.
