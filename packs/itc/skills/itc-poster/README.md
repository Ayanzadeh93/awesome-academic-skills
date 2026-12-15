# itc-poster

Use when preparing an ITC poster: 2027 poster proposals of two pages for late-breaking results due 9 July, the 2026 authors page with regular posters of a 1 to 4 page abstract in the exhibit hall, the AI User Forum and the rule that a poster does not block a later paper. Does not design the poster.

Venue: **ITC** (Electronic test).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/itc-poster/` | `~/.claude/skills/itc-poster/` |
| Codex | `.agents/skills/itc-poster/` | `~/.agents/skills/itc-poster/` |
| Antigravity | `.agents/skills/itc-poster/` | `~/.gemini/config/skills/itc-poster/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/itc/skills/itc-poster ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/itc/skills/itc-poster ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/itc/skills/itc-poster ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://www.itctestweek.org/wp-content/uploads/2026/10/ITC_2027_CFP_v2026Oct10.pdf and to follow that page when they disagree.
