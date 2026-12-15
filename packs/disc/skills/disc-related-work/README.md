# disc-related-work

Use when writing the related-work discussion of a DISC paper: positioning against prior bounds and protocols, third-person self-citation, no anonymized key references, verified references and a brief announcement that points to its full version. Based on the 2026 call. Does not search the literature.

Venue: **DISC** (Distributed computing).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/disc-related-work/` | `~/.claude/skills/disc-related-work/` |
| Codex | `.agents/skills/disc-related-work/` | `~/.agents/skills/disc-related-work/` |
| Antigravity | `.agents/skills/disc-related-work/` | `~/.gemini/config/skills/disc-related-work/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/disc/skills/disc-related-work ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/disc/skills/disc-related-work ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/disc/skills/disc-related-work ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://www.disc-conference.org/wp/disc2026/call-for-papers/ and to follow that page when they disagree.
