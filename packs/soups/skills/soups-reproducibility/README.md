# soups-reproducibility

Use when making a SOUPS study replicable: the call's appendix rules for study materials, full non-shortened links, long-term archives such as osf.io or Dataverse, and the fact that reviewers need not read appendices. Does not host files.

Venue: **SOUPS** (Usable privacy and security).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/soups-reproducibility/` | `~/.claude/skills/soups-reproducibility/` |
| Codex | `.agents/skills/soups-reproducibility/` | `~/.agents/skills/soups-reproducibility/` |
| Antigravity | `.agents/skills/soups-reproducibility/` | `~/.gemini/config/skills/soups-reproducibility/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/soups/skills/soups-reproducibility ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/soups/skills/soups-reproducibility ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/soups/skills/soups-reproducibility ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://www.usenix.org/conference/soups2025/call-for-papers and to follow that page when they disagree.
