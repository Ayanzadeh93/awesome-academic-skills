# ecir-artifact

Use when releasing code, runs, models or data for an ECIR paper: anonymous at review for double-blind tracks, permanent repositories for resource papers, licences and maintenance plans. Does not claim an ECIR badge, which the calls do not describe.

Venue: **ECIR** (Information retrieval).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/ecir-artifact/` | `~/.claude/skills/ecir-artifact/` |
| Codex | `.agents/skills/ecir-artifact/` | `~/.agents/skills/ecir-artifact/` |
| Antigravity | `.agents/skills/ecir-artifact/` | `~/.gemini/config/skills/ecir-artifact/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/ecir/skills/ecir-artifact ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/ecir/skills/ecir-artifact ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/ecir/skills/ecir-artifact ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://www.ecir2027.co.uk/call-for-full-papers and to follow that page when they disagree.
