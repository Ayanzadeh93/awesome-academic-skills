# usenix-atc-author-response

Use when writing a USENIX ATC rebuttal: a three-day optional window limited to correcting factual errors and answering reviewer questions, with no new experiments, no post-submission work and no promises of future work. Does not write the response.

Venue: **USENIX ATC** (Computer systems).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/usenix-atc-author-response/` | `~/.claude/skills/usenix-atc-author-response/` |
| Codex | `.agents/skills/usenix-atc-author-response/` | `~/.agents/skills/usenix-atc-author-response/` |
| Antigravity | `.agents/skills/usenix-atc-author-response/` | `~/.gemini/config/skills/usenix-atc-author-response/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/usenix-atc/skills/usenix-atc-author-response ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/usenix-atc/skills/usenix-atc-author-response ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/usenix-atc/skills/usenix-atc-author-response ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://www.usenix.org/conference/atc25/call-for-papers and to follow that page when they disagree.
