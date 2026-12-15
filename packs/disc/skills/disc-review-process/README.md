# disc-review-process

Use when anticipating DISC reviews: relaxed double-blind, conflict-of-interest definition, reviewer confidentiality and the ban on uploading submissions to LLMs, the authors-as-reviewers expectation and final decisions. The call states no review form. Does not predict scores.

Venue: **DISC** (Distributed computing).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/disc-review-process/` | `~/.claude/skills/disc-review-process/` |
| Codex | `.agents/skills/disc-review-process/` | `~/.agents/skills/disc-review-process/` |
| Antigravity | `.agents/skills/disc-review-process/` | `~/.gemini/config/skills/disc-review-process/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/disc/skills/disc-review-process ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/disc/skills/disc-review-process ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/disc/skills/disc-review-process ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://www.disc-conference.org/wp/disc2026/call-for-papers/ and to follow that page when they disagree.
