# ecir-reproducibility

Use when making an ECIR paper reproducible, or writing for the replicability track: anonymous code at review, permanent repositories, documented preparation, and the terms the ACM artifact badging guidelines define. Does not certify results.

Venue: **ECIR** (Information retrieval).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/ecir-reproducibility/` | `~/.claude/skills/ecir-reproducibility/` |
| Codex | `.agents/skills/ecir-reproducibility/` | `~/.agents/skills/ecir-reproducibility/` |
| Antigravity | `.agents/skills/ecir-reproducibility/` | `~/.gemini/config/skills/ecir-reproducibility/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/ecir/skills/ecir-reproducibility ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/ecir/skills/ecir-reproducibility ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/ecir/skills/ecir-reproducibility ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://www.ecir2027.co.uk/call-for-full-papers and to follow that page when they disagree.
