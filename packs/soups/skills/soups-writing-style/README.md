# soups-writing-style

Use when drafting or editing a SOUPS paper: the content the call requires, the abstract sentence on the contribution, inclusive and respectful framing, third-person self-citation, and title prefixes for SoK and Replication. Does not write the text.

Venue: **SOUPS** (Usable privacy and security).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/soups-writing-style/` | `~/.claude/skills/soups-writing-style/` |
| Codex | `.agents/skills/soups-writing-style/` | `~/.agents/skills/soups-writing-style/` |
| Antigravity | `.agents/skills/soups-writing-style/` | `~/.gemini/config/skills/soups-writing-style/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/soups/skills/soups-writing-style ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/soups/skills/soups-writing-style ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/soups/skills/soups-writing-style ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://www.usenix.org/conference/soups2025/call-for-papers and to follow that page when they disagree.
