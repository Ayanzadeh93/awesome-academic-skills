# bpm-supplementary

Use when deciding what goes in the BPM paper and what goes in linked supplementary material, given a 16-page limit that includes references and appendices and the call's requirement to link artifacts and anonymise supplements. Does not allow extra pages, since the call gives none.

Venue: **BPM** (Business process management).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/bpm-supplementary/` | `~/.claude/skills/bpm-supplementary/` |
| Codex | `.agents/skills/bpm-supplementary/` | `~/.agents/skills/bpm-supplementary/` |
| Antigravity | `.agents/skills/bpm-supplementary/` | `~/.gemini/config/skills/bpm-supplementary/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/bpm/skills/bpm-supplementary ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/bpm/skills/bpm-supplementary ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/bpm/skills/bpm-supplementary ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://www.yorku.ca/events/bpm2026/calls/call-for-research-papers/ and to follow that page when they disagree.
