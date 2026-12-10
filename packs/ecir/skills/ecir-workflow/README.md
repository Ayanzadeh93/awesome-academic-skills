# ecir-workflow

Use when scheduling an ECIR submission: abstract and paper deadlines per track, the two-stage review, notification, camera-ready, registration and in-person presentation. Assigns owners and dates from the 2027 cycle. Does not write sections.

Venue: **ECIR** (Information retrieval).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/ecir-workflow/` | `~/.claude/skills/ecir-workflow/` |
| Codex | `.agents/skills/ecir-workflow/` | `~/.agents/skills/ecir-workflow/` |
| Antigravity | `.agents/skills/ecir-workflow/` | `~/.gemini/config/skills/ecir-workflow/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/ecir/skills/ecir-workflow ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/ecir/skills/ecir-workflow ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/ecir/skills/ecir-workflow ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://www.ecir2027.co.uk/call-for-full-papers and to follow that page when they disagree.
