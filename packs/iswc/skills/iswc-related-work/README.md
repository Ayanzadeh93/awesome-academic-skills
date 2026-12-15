# iswc-related-work

Use when positioning an ISWC paper: grounding in the literature is a review criterion, own work is cited in third person, and the prior-publication rule bars work under review, published or accepted elsewhere, with workshop papers allowed if rights remain. These are the 2024 rules. Does not choose citations.

Venue: **ISWC** (Semantic Web and knowledge graphs).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/iswc-related-work/` | `~/.claude/skills/iswc-related-work/` |
| Codex | `.agents/skills/iswc-related-work/` | `~/.agents/skills/iswc-related-work/` |
| Antigravity | `.agents/skills/iswc-related-work/` | `~/.gemini/config/skills/iswc-related-work/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/iswc/skills/iswc-related-work ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/iswc/skills/iswc-related-work ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/iswc/skills/iswc-related-work ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://iswc.umbc.edu/call-for-research-track-papers/ and to follow that page when they disagree.
