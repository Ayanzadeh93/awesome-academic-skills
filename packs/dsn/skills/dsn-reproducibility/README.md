# dsn-reproducibility

Use when making a DSN paper reproducible: the call's expectation of enough detail in every paper, the open-science policy, the declaration of artifact intent at submission, and what to archive on Zenodo or Figshare. Does not run the artifact.

Venue: **DSN** (Dependable and secure systems).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/dsn-reproducibility/` | `~/.claude/skills/dsn-reproducibility/` |
| Codex | `.agents/skills/dsn-reproducibility/` | `~/.agents/skills/dsn-reproducibility/` |
| Antigravity | `.agents/skills/dsn-reproducibility/` | `~/.gemini/config/skills/dsn-reproducibility/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/dsn/skills/dsn-reproducibility ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/dsn/skills/dsn-reproducibility ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/dsn/skills/dsn-reproducibility ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://dsn2027-berlin.github.io/call-for-contributions/ and to follow that page when they disagree.
