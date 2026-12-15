# disc-supplementary

Use when deciding where long proofs, extra experiments and the full version go for DISC: one submission with no page limit, the 15-page window, no separate supplement described, and the final 15-page proceedings limit. Based on the 2026 call. Does not state a supplement upload.

Venue: **DISC** (Distributed computing).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/disc-supplementary/` | `~/.claude/skills/disc-supplementary/` |
| Codex | `.agents/skills/disc-supplementary/` | `~/.agents/skills/disc-supplementary/` |
| Antigravity | `.agents/skills/disc-supplementary/` | `~/.gemini/config/skills/disc-supplementary/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/disc/skills/disc-supplementary ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/disc/skills/disc-supplementary ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/disc/skills/disc-supplementary ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://www.disc-conference.org/wp/disc2026/call-for-papers/ and to follow that page when they disagree.
