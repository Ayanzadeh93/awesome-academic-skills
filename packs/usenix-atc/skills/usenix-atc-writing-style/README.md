# usenix-atc-writing-style

Use when drafting a USENIX ATC paper: the structure of a good submission, an abstract and introduction focused on the difference from what exists, no over-claiming, disclosure of what is and is not implemented, and the generative-AI attestation. Does not write the text.

Venue: **USENIX ATC** (Computer systems).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/usenix-atc-writing-style/` | `~/.claude/skills/usenix-atc-writing-style/` |
| Codex | `.agents/skills/usenix-atc-writing-style/` | `~/.agents/skills/usenix-atc-writing-style/` |
| Antigravity | `.agents/skills/usenix-atc-writing-style/` | `~/.gemini/config/skills/usenix-atc-writing-style/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/usenix-atc/skills/usenix-atc-writing-style ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/usenix-atc/skills/usenix-atc-writing-style ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/usenix-atc/skills/usenix-atc-writing-style ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://www.usenix.org/conference/atc25/call-for-papers and to follow that page when they disagree.
