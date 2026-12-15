# ecir-writing-style

Use when writing or tightening an ECIR paper in Springer LNCS style: 12 pages for full papers, 6 for short, with references unlimited and appendices counted, and an abstract that works in reviewer bidding. Does not check the template.

Venue: **ECIR** (Information retrieval).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/ecir-writing-style/` | `~/.claude/skills/ecir-writing-style/` |
| Codex | `.agents/skills/ecir-writing-style/` | `~/.agents/skills/ecir-writing-style/` |
| Antigravity | `.agents/skills/ecir-writing-style/` | `~/.gemini/config/skills/ecir-writing-style/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/ecir/skills/ecir-writing-style ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/ecir/skills/ecir-writing-style ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/ecir/skills/ecir-writing-style ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://www.ecir2027.co.uk/call-for-full-papers and to follow that page when they disagree.
