# icdt-experiments

Use when presenting ICDT results: precise theorems, proof sketches in the body and full proofs in the marked appendix, plus the AI disclosure rule for proofs, code, datasets and figures. The call mentions no experiments. Lists what to state. Does not prove anything.

Venue: **ICDT** (Database theory).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/icdt-experiments/` | `~/.claude/skills/icdt-experiments/` |
| Codex | `.agents/skills/icdt-experiments/` | `~/.agents/skills/icdt-experiments/` |
| Antigravity | `.agents/skills/icdt-experiments/` | `~/.gemini/config/skills/icdt-experiments/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/icdt/skills/icdt-experiments ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/icdt/skills/icdt-experiments ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/icdt/skills/icdt-experiments ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://edbticdt2027.github.io/contents/ICDT_CFP.html and to follow that page when they disagree.
