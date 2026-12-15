# icws-related-work

Use when writing related work for an ICWS submission under double-blind rules: names, affiliations and links removed, prior work in the third person or with blinded references, preprints allowed, and no simultaneous submission. Does not search the literature.

Venue: **ICWS** (Web and service computing).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/icws-related-work/` | `~/.claude/skills/icws-related-work/` |
| Codex | `.agents/skills/icws-related-work/` | `~/.agents/skills/icws-related-work/` |
| Antigravity | `.agents/skills/icws-related-work/` | `~/.gemini/config/skills/icws-related-work/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/icws/skills/icws-related-work ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/icws/skills/icws-related-work ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/icws/skills/icws-related-work ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://services.conferences.computer.org/2026/icws/icws-call-for-papers/ and to follow that page when they disagree.
