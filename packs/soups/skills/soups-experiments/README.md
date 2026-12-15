# soups-experiments

Use when reporting a SOUPS study: the call accepts qualitative and quantitative methods and sets ethics expectations (consent, minimal risk, fair pay for crowdworkers, images of participants) but no statistical standard. Lists what to report. Does not run the study.

Venue: **SOUPS** (Usable privacy and security).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/soups-experiments/` | `~/.claude/skills/soups-experiments/` |
| Codex | `.agents/skills/soups-experiments/` | `~/.agents/skills/soups-experiments/` |
| Antigravity | `.agents/skills/soups-experiments/` | `~/.gemini/config/skills/soups-experiments/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/soups/skills/soups-experiments ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/soups/skills/soups-experiments ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/soups/skills/soups-experiments ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://www.usenix.org/conference/soups2025/call-for-papers and to follow that page when they disagree.
