# itc-author-response

Use when asked about an author response at ITC: the 2026 and 2027 calls describe none, only notification and the later steps for IEEE Xplore inclusion sent directly to authors. This skill says what is and is not stated. Does not invent a rebuttal.

Venue: **ITC** (Electronic test).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/itc-author-response/` | `~/.claude/skills/itc-author-response/` |
| Codex | `.agents/skills/itc-author-response/` | `~/.agents/skills/itc-author-response/` |
| Antigravity | `.agents/skills/itc-author-response/` | `~/.gemini/config/skills/itc-author-response/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/itc/skills/itc-author-response ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/itc/skills/itc-author-response ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/itc/skills/itc-author-response ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://www.itctestweek.org/wp-content/uploads/2026/10/ITC_2027_CFP_v2026Oct10.pdf and to follow that page when they disagree.
