# ecai-topic-selection

Use when judging whether a paper belongs in the ECAI Main Track, the Responsible AI track or PAIS, or whether IJCAI, AAAI, NeurIPS, a specialist venue or a journal is a better home. Tests fit against the 2027 call. Does not draft the paper.

Venue: **ECAI** (Artificial intelligence).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/ecai-topic-selection/` | `~/.claude/skills/ecai-topic-selection/` |
| Codex | `.agents/skills/ecai-topic-selection/` | `~/.agents/skills/ecai-topic-selection/` |
| Antigravity | `.agents/skills/ecai-topic-selection/` | `~/.gemini/config/skills/ecai-topic-selection/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/ecai/skills/ecai-topic-selection ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/ecai/skills/ecai-topic-selection ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/ecai/skills/ecai-topic-selection ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://ecai2027.org/calls/main-track.html and to follow that page when they disagree.
