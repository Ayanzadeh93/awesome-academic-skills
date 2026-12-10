# ecir-author-response

Use when you receive ECIR reviews and want to know what to do: the 2027 calls describe no author response, so this explains what is stated, what to do with the reviews, and how to prepare camera-ready changes. Does not invent a rebuttal window.

Venue: **ECIR** (Information retrieval).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/ecir-author-response/` | `~/.claude/skills/ecir-author-response/` |
| Codex | `.agents/skills/ecir-author-response/` | `~/.agents/skills/ecir-author-response/` |
| Antigravity | `.agents/skills/ecir-author-response/` | `~/.gemini/config/skills/ecir-author-response/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/ecir/skills/ecir-author-response ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/ecir/skills/ecir-author-response ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/ecir/skills/ecir-author-response ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://www.ecir2027.co.uk/call-for-full-papers and to follow that page when they disagree.
