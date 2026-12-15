# dsn-artifact

Use when preparing a DSN artifact for accepted papers: IEEE Xplore badges Available, Reviewed and Reproducible, Zenodo or Figshare archiving, single-blind evaluation, kick-the-tires, the Distinguished Artifact Award and the 2027 dates. Does not run the artifact.

Venue: **DSN** (Dependable and secure systems).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/dsn-artifact/` | `~/.claude/skills/dsn-artifact/` |
| Codex | `.agents/skills/dsn-artifact/` | `~/.agents/skills/dsn-artifact/` |
| Antigravity | `.agents/skills/dsn-artifact/` | `~/.gemini/config/skills/dsn-artifact/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/dsn/skills/dsn-artifact ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/dsn/skills/dsn-artifact ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/dsn/skills/dsn-artifact ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://dsn2027-berlin.github.io/call-for-contributions/ and to follow that page when they disagree.
