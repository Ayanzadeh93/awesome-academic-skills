# usenix-atc-topic-selection

Use when deciding whether work fits USENIX ATC: practical computer systems with implementations and experimental results, full versus short papers, the deployed systems track and the value placed on artifacts. Reports fit and track. Does not rank ideas.

Venue: **USENIX ATC** (Computer systems).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/usenix-atc-topic-selection/` | `~/.claude/skills/usenix-atc-topic-selection/` |
| Codex | `.agents/skills/usenix-atc-topic-selection/` | `~/.agents/skills/usenix-atc-topic-selection/` |
| Antigravity | `.agents/skills/usenix-atc-topic-selection/` | `~/.gemini/config/skills/usenix-atc-topic-selection/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/usenix-atc/skills/usenix-atc-topic-selection ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/usenix-atc/skills/usenix-atc-topic-selection ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/usenix-atc/skills/usenix-atc-topic-selection ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://www.usenix.org/conference/atc25/call-for-papers and to follow that page when they disagree.
