---
name: sat-supplementary
description: Use when deciding what goes in the SAT body, the appendices and the single-file supplement. The call says reviewers need not read appendices and consult the supplement at their discretion. Gives a placement table. Does not state an appendix page limit, which the call does not give.
---

# SAT supplementary material

## What the call says

- Page limits for long, short and tool papers exclude references and appendices.
- Papers must be self-contained in the chosen limit, and "reviewers are not required to read appendices".
- A supplement may contain detailed proofs, examples, software, detailed experimental data or other related material, to be consulted at the reviewers' discretion, and handled with the same confidentiality as the paper.
- The supplement must be a single file: `.tar.gz`, `.tgz`, `.gz` or `.zip`.

Read on 2026-12-14 from https://satisfiability.org/SAT26/pages/cfp. The call text gives no page limit for appendices. Ask the PC chairs or check the submission system if the length matters to you.

## Placement table

| Material | Placement |
|---|---|
| Main theorem and the idea of its proof | Body |
| Full proof of a lemma that the argument needs | Appendix, plus a clear sentence in the body saying what it states |
| Long case analyses and routine calculations | Appendix |
| Encoding details and variants | Appendix |
| Per-instance tables, extra plots | Supplement |
| Solver and scripts | Supplement and artifact |
| Raw logs | Supplement |

## Rules

1. The body alone must support every claim a reviewer scores.
2. Each appendix item is introduced by a pointer from the body.
3. Mark appendices clearly, with a heading, so that they are excluded from the page count under the call's rule.
4. Do not put an essential figure only in the supplement.
5. Keep the supplement identifiable by a README and a manifest.

## Anonymity

Review is single-blind, so reviewers can see authors. The supplement does not have to be anonymised, but remove anything private such as access tokens or file system paths with usernames.

## Check list

```bash
tar tzf supplement.tar.gz | head -50
tar xzf supplement.tar.gz -O supplement/README.md | head -30
grep -R -n -E '/home/|password|token|secret' supplement/ || echo "no private strings found"
```

The last command only flags obvious strings. Read the archive.

## Output

```text
[Body supports every scored claim] yes/no [Appendices introduced from the body] yes/no
[Supplement single file, allowed format] yes/no [README and manifest] yes/no
[Private strings removed] yes/no
```

## Reverify each cycle

- The reviewers-need-not-read statement and the supplement format.
