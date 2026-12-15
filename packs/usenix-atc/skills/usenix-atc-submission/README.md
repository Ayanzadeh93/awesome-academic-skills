# usenix-atc-submission

Use when auditing the final USENIX ATC PDF: US letter, two columns in a 7 by 9 inch block, 10-point type on 12-point leading, 12 or 6 pages, numbered pages, hyperlinked references, double-blind anonymity, the deployed-track exception and the AI attestation. Reports blockers. Does not edit.

Venue: **USENIX ATC** (Computer systems).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/usenix-atc-submission/` | `~/.claude/skills/usenix-atc-submission/` |
| Codex | `.agents/skills/usenix-atc-submission/` | `~/.agents/skills/usenix-atc-submission/` |
| Antigravity | `.agents/skills/usenix-atc-submission/` | `~/.gemini/config/skills/usenix-atc-submission/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/usenix-atc/skills/usenix-atc-submission ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/usenix-atc/skills/usenix-atc-submission ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/usenix-atc/skills/usenix-atc-submission ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://www.usenix.org/conference/atc25/call-for-papers and to follow that page when they disagree.
