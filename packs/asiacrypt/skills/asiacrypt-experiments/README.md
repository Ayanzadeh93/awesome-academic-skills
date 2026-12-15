# asiacrypt-experiments

Use when reporting implementations, benchmarks, cryptanalysis or concrete-security numbers in an Asiacrypt paper: the platform, the code, how the figures were obtained and what the artifact process will later ask for. Does not run experiments.

Venue: **ASIACRYPT** (Cryptography).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/asiacrypt-experiments/` | `~/.claude/skills/asiacrypt-experiments/` |
| Codex | `.agents/skills/asiacrypt-experiments/` | `~/.agents/skills/asiacrypt-experiments/` |
| Antigravity | `.agents/skills/asiacrypt-experiments/` | `~/.gemini/config/skills/asiacrypt-experiments/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/asiacrypt/skills/asiacrypt-experiments ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/asiacrypt/skills/asiacrypt-experiments ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/asiacrypt/skills/asiacrypt-experiments ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://asiacrypt.iacr.org/2026/callforpapers.php and to follow that page when they disagree.
