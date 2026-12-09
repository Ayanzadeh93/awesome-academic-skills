# aied-related-work

Use when positioning an AIED paper across AI, learning sciences and policy literatures under double-masked review: citing your own work in the third person, masking system names, and what the call does not say about preprints or dual submission. Does not run the search.

Venue: **AIED** (Artificial intelligence in education).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/aied-related-work/` | `~/.claude/skills/aied-related-work/` |
| Codex | `.agents/skills/aied-related-work/` | `~/.agents/skills/aied-related-work/` |
| Antigravity | `.agents/skills/aied-related-work/` | `~/.gemini/config/skills/aied-related-work/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/aied/skills/aied-related-work ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/aied/skills/aied-related-work ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/aied/skills/aied-related-work ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://aied-conference.com/2027/call-for-papers/main-track and to follow that page when they disagree.
