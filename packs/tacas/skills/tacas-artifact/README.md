# tacas-artifact

Use when preparing a TACAS 2027 artifact for OpenReview: the mandatory 29 October submission for tool and demo papers, the January voluntary route, the README and LICENSE contents, VM or Docker packaging, the smoke test and the open rebuttal. Does not promise a badge.

Venue: **TACAS** (Verification and analysis tools).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/tacas-artifact/` | `~/.claude/skills/tacas-artifact/` |
| Codex | `.agents/skills/tacas-artifact/` | `~/.agents/skills/tacas-artifact/` |
| Antigravity | `.agents/skills/tacas-artifact/` | `~/.gemini/config/skills/tacas-artifact/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/tacas/skills/tacas-artifact ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/tacas/skills/tacas-artifact ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/tacas/skills/tacas-artifact ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://etaps.org/2027/conferences/tacas/ and to follow that page when they disagree.
