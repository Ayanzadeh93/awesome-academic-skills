# disc-author-response

Use when the DISC rebuttal phase opens, 21-25 July in the 2026 cycle, and you draft the response to reviewers. The call names the phase and its dates but gives no length or format, so this is advice. Does not invent a word limit or promise a decision change.

Venue: **DISC** (Distributed computing).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/disc-author-response/` | `~/.claude/skills/disc-author-response/` |
| Codex | `.agents/skills/disc-author-response/` | `~/.agents/skills/disc-author-response/` |
| Antigravity | `.agents/skills/disc-author-response/` | `~/.gemini/config/skills/disc-author-response/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/disc/skills/disc-author-response ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/disc/skills/disc-author-response ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/disc/skills/disc-author-response ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://www.disc-conference.org/wp/disc2026/call-for-papers/ and to follow that page when they disagree.
