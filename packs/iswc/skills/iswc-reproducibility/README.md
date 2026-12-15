# iswc-reproducibility

Use when writing the ISWC Supplemental Material Statement: a mandatory statement at the end of the submission pointing to datasets, queries, code, proofs and configuration, with a justification where resources cannot be shared, evaluated by reviewers. These are the 2024 rules. Does not host files.

Venue: **ISWC** (Semantic Web and knowledge graphs).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/iswc-reproducibility/` | `~/.claude/skills/iswc-reproducibility/` |
| Codex | `.agents/skills/iswc-reproducibility/` | `~/.agents/skills/iswc-reproducibility/` |
| Antigravity | `.agents/skills/iswc-reproducibility/` | `~/.gemini/config/skills/iswc-reproducibility/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/iswc/skills/iswc-reproducibility ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/iswc/skills/iswc-reproducibility ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/iswc/skills/iswc-reproducibility ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://iswc.umbc.edu/call-for-research-track-papers/ and to follow that page when they disagree.
