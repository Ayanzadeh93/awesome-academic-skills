# caise-related-work

Use when writing or auditing the related work of a CAiSE paper, positioning against the state of the art as the call requires, citing across IS Engineering subfields to avoid silos and treating the suggested Pastor et al. 2026 article. Does not claim a complete survey.

Venue: **CAiSE** (Information systems engineering).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/caise-related-work/` | `~/.claude/skills/caise-related-work/` |
| Codex | `.agents/skills/caise-related-work/` | `~/.agents/skills/caise-related-work/` |
| Antigravity | `.agents/skills/caise-related-work/` | `~/.gemini/config/skills/caise-related-work/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/caise/skills/caise-related-work ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/caise/skills/caise-related-work ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/caise/skills/caise-related-work ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://caise2027seville.org/calls/papers/ and to follow that page when they disagree.
