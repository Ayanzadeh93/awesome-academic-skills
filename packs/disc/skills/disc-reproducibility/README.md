# disc-reproducibility

Use when making a DISC paper verifiable: full proofs of all claims in the submission, an explicit model, pseudocode that matches the proofs, and any experiment described fully. The 2026 call has no reproducibility checklist. Does not run a checker.

Venue: **DISC** (Distributed computing).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/disc-reproducibility/` | `~/.claude/skills/disc-reproducibility/` |
| Codex | `.agents/skills/disc-reproducibility/` | `~/.agents/skills/disc-reproducibility/` |
| Antigravity | `.agents/skills/disc-reproducibility/` | `~/.gemini/config/skills/disc-reproducibility/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/disc/skills/disc-reproducibility ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/disc/skills/disc-reproducibility ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/disc/skills/disc-reproducibility ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://www.disc-conference.org/wp/disc2026/call-for-papers/ and to follow that page when they disagree.
