# tacas-writing-style

Use when drafting or revising the body of a TACAS paper in any of its four categories: precise claims about soundness and scope, the data availability statement, third-person self-citation for research papers and tool-paper structure. Does not rewrite prose for you.

Venue: **TACAS** (Verification and analysis tools).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/tacas-writing-style/` | `~/.claude/skills/tacas-writing-style/` |
| Codex | `.agents/skills/tacas-writing-style/` | `~/.agents/skills/tacas-writing-style/` |
| Antigravity | `.agents/skills/tacas-writing-style/` | `~/.gemini/config/skills/tacas-writing-style/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/tacas/skills/tacas-writing-style ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/tacas/skills/tacas-writing-style ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/tacas/skills/tacas-writing-style ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://etaps.org/2027/conferences/tacas/ and to follow that page when they disagree.
