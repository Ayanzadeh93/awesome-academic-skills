# Awesome Academic Skills

**Curated AI agent skills for real academic research workflows.**

Skills that help with literature review, experimental design, paper writing, presentations, peer review, and conference workflows (CVPR, ECCV, IEEE, NeurIPS, etc.).

These are practical, focused skills — not generic prompts. Each one is a self-contained `SKILL.md` that coding agents (Claude Code, Codex, Cursor, Gemini CLI, etc.) can load when relevant.

## Why this repo

Most large skill collections are either general-purpose or heavily focused on biology/chemistry. This one is aimed at computer science, AI/ML, computer vision, and related fields where researchers need help with:

- Turning papers into clear conference talks and posters
- Writing and revising manuscripts with accurate claims
- Structuring literature reviews and related work
- Preparing rebuttals and reviewer responses
- Designing and documenting experiments

## Categories

| Category | Description | Status |
|----------|-------------|--------|
| [presentations](skills/presentations/) | Conference talks, oral presentations, posters | Starter skills added |
| [writing](skills/writing/) | Paper writing, related work, abstracts, rebuttals | Coming |
| [literature](skills/literature/) | Literature search, related work synthesis, paper reading | Coming |
| [experiments](skills/experiments/) | Experiment design, ablations, result analysis | Coming |
| [review](skills/review/) | Peer review, self-review, quality checks | Coming |

## Starter Skills

### Presentations
- **[academic-slides](skills/presentations/academic-slides/)** — Structure a research talk (narrative arc, one idea per slide, claim-style titles, backup slides for Q&A).
- **[cvpr-poster](skills/presentations/cvpr-poster/)** — Plan a conference poster with clear visual hierarchy and print constraints.

## How to use

1. Clone or browse the skill folders.
2. Copy the skill folder into your agent's skills directory (or point your agent at the `SKILL.md`).
3. Ask for the task in natural language — the agent should pick up the skill when relevant.

Most skills follow the standard Agent Skills format (`SKILL.md` with YAML frontmatter).

## Contributing

Contributions are welcome. Preferred skills:
- Focused on a specific academic task
- Honest about what they can and cannot do
- Include clear workflow steps
- Avoid overclaiming ("best", "perfect", "1000 skills", etc.)

See [CONTRIBUTING.md](CONTRIBUTING.md).

## Related collections

- [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills) — Large science-focused collection (~177 skills)
- [EvoScientist/EvoSkills](https://github.com/EvoScientist/EvoSkills) — Research lifecycle skills including academic-slides
- [VoltAgent/awesome-agent-skills](https://github.com/VoltAgent/awesome-agent-skills) — Broad 1000+ skill index

---

**Status**: Early collection. Starter skills and structure are in place. More skills will be added based on real research needs.
