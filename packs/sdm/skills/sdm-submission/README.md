# sdm-submission

Use when auditing the final SDM PDF: eight pages including text and figures, U.S. Letter, SIAM double-column macro, triple-blind anonymization with rejection without review for violations, and the LLM disclosure in the form. Reports blockers. Does not edit.

Venue: **SDM** (Data mining).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/sdm-submission/` | `~/.claude/skills/sdm-submission/` |
| Codex | `.agents/skills/sdm-submission/` | `~/.agents/skills/sdm-submission/` |
| Antigravity | `.agents/skills/sdm-submission/` | `~/.gemini/config/skills/sdm-submission/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/sdm/skills/sdm-submission ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/sdm/skills/sdm-submission ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/sdm/skills/sdm-submission ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://lists.tu-clausthal.de/pipermail/ifi-ci-event/Week-of-Mon-20260330/009649.html and to follow that page when they disagree.
