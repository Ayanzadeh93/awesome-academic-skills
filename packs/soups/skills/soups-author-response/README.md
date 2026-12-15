# soups-author-response

Use when answering SOUPS reviews: the early-rejection appeal that must cite concrete factual disagreements, the short response after the second round of reviews, the one-week window and the rule that late responses are not accepted. Does not write the response.

Venue: **SOUPS** (Usable privacy and security).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/soups-author-response/` | `~/.claude/skills/soups-author-response/` |
| Codex | `.agents/skills/soups-author-response/` | `~/.agents/skills/soups-author-response/` |
| Antigravity | `.agents/skills/soups-author-response/` | `~/.gemini/config/skills/soups-author-response/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/soups/skills/soups-author-response ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/soups/skills/soups-author-response ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/soups/skills/soups-author-response ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://www.usenix.org/conference/soups2025/call-for-papers and to follow that page when they disagree.
