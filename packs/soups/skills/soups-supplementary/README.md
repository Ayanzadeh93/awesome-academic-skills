# soups-supplementary

Use when assembling SOUPS appendices and extra pages: unlimited pages for references and appendices at submission, the 12 and 20 page camera-ready limits, de-identified appendices and figures, and the rule that the paper stands alone. Does not trim the paper.

Venue: **SOUPS** (Usable privacy and security).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/soups-supplementary/` | `~/.claude/skills/soups-supplementary/` |
| Codex | `.agents/skills/soups-supplementary/` | `~/.agents/skills/soups-supplementary/` |
| Antigravity | `.agents/skills/soups-supplementary/` | `~/.gemini/config/skills/soups-supplementary/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/soups/skills/soups-supplementary ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/soups/skills/soups-supplementary ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/soups/skills/soups-supplementary ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://www.usenix.org/conference/soups2025/call-for-papers and to follow that page when they disagree.
