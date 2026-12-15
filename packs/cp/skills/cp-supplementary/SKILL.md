---
name: cp-supplementary
description: Use when deciding what goes in the CP body, the clearly marked appendix of up to 6 pages (full) or 3 pages (short) that does not count toward the limit, and anonymised supplemental material. Gives a placement table. Does not allow an unmarked appendix to be uncounted.
---

# CP supplementary material

## What the 2026 call says

- Full papers have up to 15 pages and short papers up to 8, with references and appendices excluded.
- Appendices of up to 6 pages for full papers and up to 3 pages for short papers can be included and will not count toward the total page count provided they are clearly marked as an appendix.
- Supplemental material, such as experimental results or code, may be referenced if this does not reveal the authors' identities.
- Papers should be self-contained and comprehensible without appendices or supplemental material. Authors should not place elements essential to the paper there. Each reviewer decides whether to refer to them.

Read on 2026-12-14 from https://satlive.org/2026/01/20/cp26-cfp.html.

## Placement table

| Material | Placement |
|---|---|
| Problem statement, model idea, main algorithm | Body |
| The headline result and its summary table | Body |
| Full proofs of lemmas the argument needs | Appendix, within 6 or 3 pages, with a body sentence saying what they show |
| Detailed model listings | Appendix or supplement |
| Per-instance tables and extra plots | Supplement |
| Code and logs | Anonymised supplement |

## Rules

1. The body supports every scored claim.
2. The appendix starts with a heading that says "Appendix", so it is clearly marked.
3. Keep it within 6 pages for a full paper and 3 for a short paper. An appendix longer than that is not what the call describes as uncounted. Check with the PC chair if you need more.
4. Introduce each appendix item from the body.
5. Do not hide limits in the appendix.

## Checking length

```bash
pdfinfo paper.pdf | awk '/^Pages/{print "total pages", $2}'
for p in $(seq 1 "$(pdfinfo paper.pdf | awk '/^Pages/{print $2}')"); do
  pdftotext -layout -f "$p" -l "$p" paper.pdf - | grep -qiE '^ *(appendix|references) *$' && echo "page $p has an appendix or references heading"
done
```

Open the PDF, since the heading test is only a guide.

## Anonymous supplement

Use an anonymising mirror. Check for names, institutions, usernames in paths and system names, before linking it.

## Output

```text
[Body supports every scored claim] yes/no [Appendix clearly marked] yes/no
[Appendix pages] <n>/<6 or 3> [Supplement link anonymous] yes/no
```

## Reverify each cycle

- The appendix allowance and the marking rule on the live call.
