# ecai-author-response

Use when drafting an ECAI author response in the 2027 response period after Phase 1: triage, correcting misreadings, answering reviewer questions, and keeping within what the call allows. Does not invent a length limit or new results.

Venue: **ECAI** (Artificial intelligence).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/ecai-author-response/` | `~/.claude/skills/ecai-author-response/` |
| Codex | `.agents/skills/ecai-author-response/` | `~/.agents/skills/ecai-author-response/` |
| Antigravity | `.agents/skills/ecai-author-response/` | `~/.gemini/config/skills/ecai-author-response/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/ecai/skills/ecai-author-response ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/ecai/skills/ecai-author-response ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/ecai/skills/ecai-author-response ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://ecai2027.org/calls/main-track.html and to follow that page when they disagree.
