# asiacrypt-submission

Use when auditing the final Asiacrypt PDF: Springer LNCS format, at most 28 pages before the references, page numbers, anonymity with no acknowledgments, fonts, the area choice, the COI declaration and the per-person submission limits. Reports blockers. Does not edit the paper.

Venue: **ASIACRYPT** (Cryptography).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/asiacrypt-submission/` | `~/.claude/skills/asiacrypt-submission/` |
| Codex | `.agents/skills/asiacrypt-submission/` | `~/.agents/skills/asiacrypt-submission/` |
| Antigravity | `.agents/skills/asiacrypt-submission/` | `~/.gemini/config/skills/asiacrypt-submission/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/asiacrypt/skills/asiacrypt-submission ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/asiacrypt/skills/asiacrypt-submission ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/asiacrypt/skills/asiacrypt-submission ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://asiacrypt.iacr.org/2026/callforpapers.php and to follow that page when they disagree.
