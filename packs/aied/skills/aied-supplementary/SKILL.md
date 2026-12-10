---
name: aied-supplementary
description: Use when deciding what to do about supplementary material for an AIED submission: appendices are not accepted, an anonymised repository or pre-registration link is allowed, and reviewers need not read either. Does not shorten the paper for you.
---

# AIED supplementary

## The 2027 rule

The Main Track call says submissions are expected to be self-contained, so appendices will not be accepted. In the interest of open science, authors may include a link to an anonymised repository, for code, data or study instruments, and a link to an anonymised pre-registration of the study plan. Reviewers are not required to view these materials to make their final recommendation.

The site also noted that the information on appendices was updated, so confirm the current wording on the live page.

## What this means for planning

There is no 50 MB upload and no appendix section. Everything a reviewer needs to judge the claims must fit in 14 pages for a full paper, or 8 for a short paper, references included.

| Stays in the paper | May go in the linked material |
|---|---|
| Design, procedure, measures, the headline result and the strongest comparison | Code and run files |
| Effect sizes, sample description and the main failure case | Full survey instruments and rubrics |
| Limits that change how to read the result | Pre-registration document |
| Ethics paragraph with sample details | Extra tables and per-item analyses |

## A test for what stays in

Ask: if a reviewer reads only the 14 pages, can they decide whether each claim is supported? If not, cut something else to make room, and do not rely on a link.

## Do not use links to extend the paper

A link that holds essential analysis works around the appendix rule and may leave reviewers unable to follow. Keep links for the material that supports the paper, such as code and instruments.

## Anonymity in the linked material

- Use an anonymous repository mirror, not a personal account.
- Strip names, institutions and funders from files and metadata.
- Mask the name of your system in the code, the README and the licence.
- Do not link a pre-registration under your own name.

```bash
git log --format='%an <%ae>' | sort -u
grep -RIiE 'surname|university of|grant' . | head
```

## After acceptance

Restore names and funders, deposit a persistent copy, and cite it in the camera-ready. The call asks for ORCIDs there.

## Output

```text
[Paper self-contained] yes/no [Appendix included] no
[Links] anonymous repo / pre-registration / none [Anonymised] yes/no
```

## Reverify each cycle

- Whether appendices become allowed and how links are described.
