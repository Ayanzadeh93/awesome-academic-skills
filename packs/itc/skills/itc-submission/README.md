# itc-submission

Use when auditing the final ITC PDF: IEEE template, up to 10 pages, an abstract of 100 words or fewer, author names, affiliations and e-mail on the submission, one or two topics, the AI appendix of up to 6 pages and the EasyChair upload. Reports blockers. Does not edit the paper.

Venue: **ITC** (Electronic test).

This folder is one skill. `SKILL.md` is what the agent loads. This README is for the person installing it.

## Install this skill

Copy the folder that contains `SKILL.md`. Start a new session after copying.

| Agent | This project | Every project |
|---|---|---|
| Claude Code | `.claude/skills/itc-submission/` | `~/.claude/skills/itc-submission/` |
| Codex | `.agents/skills/itc-submission/` | `~/.agents/skills/itc-submission/` |
| Antigravity | `.agents/skills/itc-submission/` | `~/.gemini/config/skills/itc-submission/` |

```bash
# Claude Code, personal install
mkdir -p ~/.claude/skills && cp -R packs/itc/skills/itc-submission ~/.claude/skills/

# Codex, personal install
mkdir -p ~/.agents/skills && cp -R packs/itc/skills/itc-submission ~/.agents/skills/

# Antigravity, personal install
mkdir -p ~/.gemini/config/skills && cp -R packs/itc/skills/itc-submission ~/.gemini/config/skills/
```

Run the copy from the repository root. The destination ends at `skills/`, so running it again updates the same folder instead of nesting a second one.

## Scope

Numbers in `SKILL.md` are snapshots. The skill tells the agent to open https://www.itctestweek.org/wp-content/uploads/2026/10/ITC_2027_CFP_v2026Oct10.pdf and to follow that page when they disagree.
