# ecir-topic-selection

Use when judging whether a paper belongs at ECIR and in which track: full, short, replicability, resource or IR-for-Good, or whether SIGIR, CIKM, RecSys, WSDM or a journal fits better. Tests fit against the 2027 calls. Does not draft the paper.

Venue: **ECIR** (Information retrieval).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/ecir-topic-selection/` | `~/.claude/skills/ecir-topic-selection/` |
| Codex | `.agents/skills/ecir-topic-selection/` | `~/.agents/skills/ecir-topic-selection/` |
| Antigravity | `.agents/skills/ecir-topic-selection/` | `~/.gemini/config/skills/ecir-topic-selection/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/ecir/skills/ecir-topic-selection ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/ecir/skills/ecir-topic-selection ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/ecir/skills/ecir-topic-selection ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://www.ecir2027.co.uk/call-for-full-papers and to follow that page when they disagree.
