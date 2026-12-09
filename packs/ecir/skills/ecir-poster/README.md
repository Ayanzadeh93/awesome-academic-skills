# ecir-poster

Use when designing a poster for an ECIR paper: one claim, one result and a spoken tour. Does not assume a board size, orientation or poster session, which the calls do not state.

Venue: **ECIR** (Information retrieval).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/ecir-poster/` | `~/.claude/skills/ecir-poster/` |
| Codex | `.agents/skills/ecir-poster/` | `~/.agents/skills/ecir-poster/` |
| Antigravity | `.agents/skills/ecir-poster/` | `~/.gemini/config/skills/ecir-poster/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/ecir/skills/ecir-poster ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/ecir/skills/ecir-poster ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/ecir/skills/ecir-poster ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://www.ecir2027.co.uk/call-for-full-papers and to follow that page when they disagree.
