# ecai-supplementary

Use when deciding what goes into ECAI supplementary material: 50 MB anonymised appendix, proofs, data or code, what must stay in the 7 pages, and how to avoid using supplements to dodge the limit. Does not shorten the paper for you.

Venue: **ECAI** (Artificial intelligence).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/ecai-supplementary/` | `~/.claude/skills/ecai-supplementary/` |
| Codex | `.agents/skills/ecai-supplementary/` | `~/.agents/skills/ecai-supplementary/` |
| Antigravity | `.agents/skills/ecai-supplementary/` | `~/.gemini/config/skills/ecai-supplementary/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/ecai/skills/ecai-supplementary ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/ecai/skills/ecai-supplementary ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/ecai/skills/ecai-supplementary ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://ecai2027.org/calls/main-track.html and to follow that page when they disagree.
