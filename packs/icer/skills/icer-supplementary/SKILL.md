---
name: icer-supplementary
description: Use when deciding what to do about supplementary material for an ICER research paper: appendices count toward the page limit, additional material must be anonymous and external, and reviewers are not asked to read it. Does not shorten the paper for you.
---

# ICER supplementary

## The 2026 rule

ICER papers must be self-contained, in the sense that reviewers can assess the contribution without referring to any external material. Appendices in the submitted PDF are considered part of the main text, so they count toward the 18-page limit and should appear before the references.

If authors want to provide additional material, such as codebooks, the call says they must do it anonymously, through an external web resource of their choice. Reviewers will neither be required nor asked to consult such resources when assessing a paper's contribution.

There is no separate supplementary upload with its own size cap in the call. Read on 2026-12-09 from the 2026 call.

## What this means for planning

Everything a reviewer needs to judge soundness, relevance and contribution must fit in 18 pages excluding references. A link is a bonus, not a place to hide method details.

| Stays in the paper | May move to an external anonymous resource |
|---|---|
| Research questions, method, headline findings and limits | The full codebook |
| Instruments, or enough of them to judge validity | Extra per-item tables |
| The analysis steps | Raw anonymised data where allowed |

## A test for what stays in

Ask: if a reviewer reads only the PDF, can they decide whether each criterion is met: prior work, soundness, advancing knowledge, clarity? If not, move the missing item in and cut something else.

## Anonymity in the linked material

The anonymisation policy applies in full.

- No names, affiliations, contributors, course numbers, IRB names or numbers, or grant titles in files, the README or the licence.
- No personal repository or lab site. Use an anonymous mirror.
- Check metadata, for example author fields in PDFs and commit history.
- Do not cover text with black boxes, because it can still be read.

```bash
git log --format='%an <%ae>' | sort -u
pdfinfo codebook.pdf | grep -E '^(Author|Title|Creator)'
grep -RIiE 'surname|university of|irb' . | head
```

## After acceptance

The final version goes through ACM TAPS. The call says nothing about supplementary material at that point, so follow the TAPS and ACM Digital Library instructions. You may restore names and archive the codebook with a persistent identifier.

## Output

```text
[Paper self-contained within 18 pages] yes/no
[Appendix before references, counted] yes/no
[External resource] anonymous / none [Anonymised] yes/no
```

## Reverify each cycle

- The page rule for appendices and the wording on external material.
