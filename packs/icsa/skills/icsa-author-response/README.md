# icsa-author-response

Use when an ICSA decision arrives and you ask whether a rebuttal exists. The 2027 call describes no author response; this covers what to do instead: read the reviews, plan the camera-ready or the invited short paper, and contact the chairs only through the allowed channel. Does not invent a response form.

Venue: **ICSA** (Software architecture).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/icsa-author-response/` | `~/.claude/skills/icsa-author-response/` |
| Codex | `.agents/skills/icsa-author-response/` | `~/.agents/skills/icsa-author-response/` |
| Antigravity | `.agents/skills/icsa-author-response/` | `~/.gemini/config/skills/icsa-author-response/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/icsa/skills/icsa-author-response ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/icsa/skills/icsa-author-response ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/icsa/skills/icsa-author-response ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://conf.researchr.org/track/icsa-2027/icsa-2027-papers and to follow that page when they disagree.
