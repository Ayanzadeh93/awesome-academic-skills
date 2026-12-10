# icsa-writing-style

Use when writing or tightening an ICSA paper in 10 pages of IEEE format with 2 extra for references: a clear architectural claim, double-anonymous prose, IEEE guidelines for AI-generated text and the open-science statement. Does not check the template.

Venue: **ICSA** (Software architecture).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/icsa-writing-style/` | `~/.claude/skills/icsa-writing-style/` |
| Codex | `.agents/skills/icsa-writing-style/` | `~/.agents/skills/icsa-writing-style/` |
| Antigravity | `.agents/skills/icsa-writing-style/` | `~/.gemini/config/skills/icsa-writing-style/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/icsa/skills/icsa-writing-style ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/icsa/skills/icsa-writing-style ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/icsa/skills/icsa-writing-style ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://conf.researchr.org/track/icsa-2027/icsa-2027-papers and to follow that page when they disagree.
