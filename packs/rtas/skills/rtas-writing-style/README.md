# rtas-writing-style

Use when drafting or cutting an RTAS paper to 11 pages of technical content in IEEEtran 10pt: state the timing properties up front, motivating real systems, lessons learned or a case study, and an AI disclosure in the Acknowledgments. Based on the 2027 pages. Does not write the paper.

Venue: **RTAS** (Real-time and embedded systems).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/rtas-writing-style/` | `~/.claude/skills/rtas-writing-style/` |
| Codex | `.agents/skills/rtas-writing-style/` | `~/.agents/skills/rtas-writing-style/` |
| Antigravity | `.agents/skills/rtas-writing-style/` | `~/.gemini/config/skills/rtas-writing-style/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/rtas/skills/rtas-writing-style ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/rtas/skills/rtas-writing-style ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/rtas/skills/rtas-writing-style ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://2027.rtas.org/cfp/ and to follow that page when they disagree.
