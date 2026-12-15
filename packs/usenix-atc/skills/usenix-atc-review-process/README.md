# usenix-atc-review-process

Use when anticipating USENIX ATC reviews: multi-round double-blind review on relevance, novelty, technical merit, correctness and clarity, early rejection, confidentiality, the conflict-of-interest definition, the ban on contacting PC members and conditional acceptance with a shepherd. Does not predict scores.

Venue: **USENIX ATC** (Computer systems).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/usenix-atc-review-process/` | `~/.claude/skills/usenix-atc-review-process/` |
| Codex | `.agents/skills/usenix-atc-review-process/` | `~/.agents/skills/usenix-atc-review-process/` |
| Antigravity | `.agents/skills/usenix-atc-review-process/` | `~/.gemini/config/skills/usenix-atc-review-process/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/usenix-atc/skills/usenix-atc-review-process ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/usenix-atc/skills/usenix-atc-review-process ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/usenix-atc/skills/usenix-atc-review-process ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://www.usenix.org/conference/atc25/call-for-papers and to follow that page when they disagree.
