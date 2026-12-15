# ijcar-author-response

Use when answering IJCAR reviews: the page lists a rebuttal on 30 to 31 March 2026 and states no length or format rule. Says what is and is not stated. Does not write the response.

Venue: **IJCAR** (Automated reasoning).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/ijcar-author-response/` | `~/.claude/skills/ijcar-author-response/` |
| Codex | `.agents/skills/ijcar-author-response/` | `~/.agents/skills/ijcar-author-response/` |
| Antigravity | `.agents/skills/ijcar-author-response/` | `~/.gemini/config/skills/ijcar-author-response/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/ijcar/skills/ijcar-author-response ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/ijcar/skills/ijcar-author-response ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/ijcar/skills/ijcar-author-response ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://tableaux-conf.github.io/web/ijcar-2026 and to follow that page when they disagree.
