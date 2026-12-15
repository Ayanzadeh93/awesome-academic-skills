# rtas-supplementary

Use when preparing the RTAS supplement: code, data sets, proofs and short demo videos as a PDF or a ZIP of at most 600 MB on HotCRP, no identifying URLs, double-anonymous content and no use to bypass the 11-page limit. Based on the 2027 pages. Does not review the content.

Venue: **RTAS** (Real-time and embedded systems).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/rtas-supplementary/` | `~/.claude/skills/rtas-supplementary/` |
| Codex | `.agents/skills/rtas-supplementary/` | `~/.agents/skills/rtas-supplementary/` |
| Antigravity | `.agents/skills/rtas-supplementary/` | `~/.gemini/config/skills/rtas-supplementary/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/rtas/skills/rtas-supplementary ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/rtas/skills/rtas-supplementary ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/rtas/skills/rtas-supplementary ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://2027.rtas.org/cfp/ and to follow that page when they disagree.
