# usenix-atc-supplementary

Use when deciding what goes in USENIX ATC appendices and extra pages: 12 pages for full and 6 for short submissions including figures and footnotes, unlimited references and appendices that the PC may skip, and the one extra page at camera-ready. Does not trim the paper.

Venue: **USENIX ATC** (Computer systems).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/usenix-atc-supplementary/` | `~/.claude/skills/usenix-atc-supplementary/` |
| Codex | `.agents/skills/usenix-atc-supplementary/` | `~/.agents/skills/usenix-atc-supplementary/` |
| Antigravity | `.agents/skills/usenix-atc-supplementary/` | `~/.gemini/config/skills/usenix-atc-supplementary/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/usenix-atc/skills/usenix-atc-supplementary ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/usenix-atc/skills/usenix-atc-supplementary ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/usenix-atc/skills/usenix-atc-supplementary ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://www.usenix.org/conference/atc25/call-for-papers and to follow that page when they disagree.
