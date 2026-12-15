# tacas-author-response

Use when writing the TACAS author rebuttal of 7 to 9 December 2026 or the separate artifact smoke-test answer and open rebuttal for tool papers. Triage reviews, answer with evidence from the submission, avoid promises. Does not state the rebuttal length, which the call does not give.

Venue: **TACAS** (Verification and analysis tools).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/tacas-author-response/` | `~/.claude/skills/tacas-author-response/` |
| Codex | `.agents/skills/tacas-author-response/` | `~/.agents/skills/tacas-author-response/` |
| Antigravity | `.agents/skills/tacas-author-response/` | `~/.gemini/config/skills/tacas-author-response/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/tacas/skills/tacas-author-response ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/tacas/skills/tacas-author-response ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/tacas/skills/tacas-author-response ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://etaps.org/2027/conferences/tacas/ and to follow that page when they disagree.
