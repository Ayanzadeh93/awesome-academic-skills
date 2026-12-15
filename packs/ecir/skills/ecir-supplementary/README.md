# ecir-supplementary

Use when deciding what ECIR submissions may carry beyond the page limit: appendices that count, references that do not, anonymous artifact repositories and the absence of a separate supplementary file in the calls. Does not shorten the paper for you.

Venue: **ECIR** (Information retrieval).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/ecir-supplementary/` | `~/.claude/skills/ecir-supplementary/` |
| Codex | `.agents/skills/ecir-supplementary/` | `~/.agents/skills/ecir-supplementary/` |
| Antigravity | `.agents/skills/ecir-supplementary/` | `~/.gemini/config/skills/ecir-supplementary/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/ecir/skills/ecir-supplementary ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/ecir/skills/ecir-supplementary ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/ecir/skills/ecir-supplementary ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://www.ecir2027.co.uk/call-for-full-papers and to follow that page when they disagree.
