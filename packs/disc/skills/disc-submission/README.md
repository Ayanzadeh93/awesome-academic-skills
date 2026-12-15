# disc-submission

Use when auditing the final DISC PDF: lipics-v2021 with the anonymous option, no names, affiliations or emails, the 15-page window or 5 pages for a brief announcement, conflicts declared and any AI disclosure. Reports blockers. Does not edit the paper.

Venue: **DISC** (Distributed computing).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/disc-submission/` | `~/.claude/skills/disc-submission/` |
| Codex | `.agents/skills/disc-submission/` | `~/.agents/skills/disc-submission/` |
| Antigravity | `.agents/skills/disc-submission/` | `~/.gemini/config/skills/disc-submission/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/disc/skills/disc-submission ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/disc/skills/disc-submission ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/disc/skills/disc-submission ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://www.disc-conference.org/wp/disc2026/call-for-papers/ and to follow that page when they disagree.
