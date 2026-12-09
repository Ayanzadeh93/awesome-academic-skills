# ecir-submission

Use when auditing the final ECIR PDF and EasyChair entry: Springer LNCS template, page limit per track including appendices, anonymisation for double-blind tracks, ORCIDs, track selection and authorship freeze. Reports blockers. Does not edit the paper.

Venue: **ECIR** (Information retrieval).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/ecir-submission/` | `~/.claude/skills/ecir-submission/` |
| Codex | `.agents/skills/ecir-submission/` | `~/.agents/skills/ecir-submission/` |
| Antigravity | `.agents/skills/ecir-submission/` | `~/.gemini/config/skills/ecir-submission/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/ecir/skills/ecir-submission ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/ecir/skills/ecir-submission ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/ecir/skills/ecir-submission ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://www.ecir2027.co.uk/call-for-full-papers and to follow that page when they disagree.
