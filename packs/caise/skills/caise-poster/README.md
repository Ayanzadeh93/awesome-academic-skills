# caise-poster

Use when making a poster for CAiSE 2027 or its forum or doctoral sessions. One claim, one architecture or model figure, the position in IS Engineering and a QR code to the archive. The main paper call describes no poster track, so follow the programme. Does not assume a board size.

Venue: **CAiSE** (Information systems engineering).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/caise-poster/` | `~/.claude/skills/caise-poster/` |
| Codex | `.agents/skills/caise-poster/` | `~/.agents/skills/caise-poster/` |
| Antigravity | `.agents/skills/caise-poster/` | `~/.gemini/config/skills/caise-poster/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/caise/skills/caise-poster ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/caise/skills/caise-poster ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/caise/skills/caise-poster ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://caise2027seville.org/calls/papers/ and to follow that page when they disagree.
