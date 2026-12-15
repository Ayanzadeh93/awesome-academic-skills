# asiacrypt-reproducibility

Use when making an Asiacrypt paper and its results reproducible: what the call states about review-window verifiability, artifacts for accepted papers, the IACR artifact archive and the three badges, and how to prepare the repository before acceptance. Does not run the artifact.

Venue: **ASIACRYPT** (Cryptography).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/asiacrypt-reproducibility/` | `~/.claude/skills/asiacrypt-reproducibility/` |
| Codex | `.agents/skills/asiacrypt-reproducibility/` | `~/.agents/skills/asiacrypt-reproducibility/` |
| Antigravity | `.agents/skills/asiacrypt-reproducibility/` | `~/.gemini/config/skills/asiacrypt-reproducibility/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/asiacrypt/skills/asiacrypt-reproducibility ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/asiacrypt/skills/asiacrypt-reproducibility ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/asiacrypt/skills/asiacrypt-reproducibility ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://asiacrypt.iacr.org/2026/callforpapers.php and to follow that page when they disagree.
