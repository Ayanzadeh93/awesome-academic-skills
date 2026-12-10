# aied-supplementary

Use when deciding what to do about supplementary material for an AIED submission: appendices are not accepted, an anonymised repository or pre-registration link is allowed, and reviewers need not read either. Does not shorten the paper for you.

Venue: **AIED** (Artificial intelligence in education).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/aied-supplementary/` | `~/.claude/skills/aied-supplementary/` |
| Codex | `.agents/skills/aied-supplementary/` | `~/.agents/skills/aied-supplementary/` |
| Antigravity | `.agents/skills/aied-supplementary/` | `~/.gemini/config/skills/aied-supplementary/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/aied/skills/aied-supplementary ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/aied/skills/aied-supplementary ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/aied/skills/aied-supplementary ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://aied-conference.com/2027/call-for-papers/main-track and to follow that page when they disagree.
