---
name: ecai-supplementary
description: Use when deciding what goes into ECAI supplementary material: 50 MB anonymised appendix, proofs, data or code, what must stay in the 7 pages, and how to avoid using supplements to dodge the limit. Does not shorten the paper for you.
---

# ECAI supplementary

## The 2027 rules

- Up to 50 MB of supplementary material may accompany a submission: a technical appendix, proofs, data or source code.
- It must be anonymised and must not hold anything that compromises double-blind review.
- Reviewers may consult it at their discretion, so anything essential to understanding or evaluating the work must be in the main paper.
- It must not be used to circumvent the page limit.

## A test for what stays in the body

Ask: if a reviewer reads only the 7 pages, can they decide whether the claim is supported? If not, move the missing item into the body and push something else out.

| Stays in the body | May move out |
|---|---|
| Definition of the method and assumptions | Long proofs after a proof sketch |
| Headline results and the strongest baseline | Extra ablations and per-dataset tables |
| Main evidence for each contribution | Hyperparameter search spaces |
| Limits that change how to read results | Extra examples, larger figures |

## Supplement layout

Start with a table of contents. Number sections to match the body. Put one sentence at the top of each part saying which claim it supports. Keep the package small enough to download.

## Anonymity in files

```bash
unzip -l supp.zip | awk '{print $4}' | head -50
du -h supp.zip
pdfinfo appendix.pdf | grep -E '^(Author|Title|Creator)'
grep -RIiE 'surname|university of|github\.com/' ./supp | head
```

- Strip names from file names and metadata.
- Remove comments and tracked changes.
- Check videos for faces, voices and logos.
- Do not link to a repository under your own name.

## Links

Links whose purpose is to provide additional submission material are not permitted during review, because the content could change. Upload the file instead.

## After acceptance

Revise the supplement for the proceedings, restore names, and archive it in a persistent repository, so that readers see substantially what reviewers saw.

## Output

```text
[Body self-contained] yes/no
[Supplement] <MB>/50 [Anonymised] yes/no
[Limit circumvented] no [External links] none
```

## Reverify each cycle

- Size cap, link rule and anonymity wording.
