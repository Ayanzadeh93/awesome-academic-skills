# sdm-writing-style

Use when drafting an SDM paper: eight pages including all text and figures in the SIAM double-column LaTeX2e macro on U.S. Letter, anonymized, with LLM use disclosed. The call gives no section or wording rules. Does not write the text.

Venue: **SDM** (Data mining).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/sdm-writing-style/` | `~/.claude/skills/sdm-writing-style/` |
| Codex | `.agents/skills/sdm-writing-style/` | `~/.agents/skills/sdm-writing-style/` |
| Antigravity | `.agents/skills/sdm-writing-style/` | `~/.gemini/config/skills/sdm-writing-style/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/sdm/skills/sdm-writing-style ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/sdm/skills/sdm-writing-style ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/sdm/skills/sdm-writing-style ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://lists.tu-clausthal.de/pipermail/ifi-ci-event/Week-of-Mon-20260330/009649.html and to follow that page when they disagree.
