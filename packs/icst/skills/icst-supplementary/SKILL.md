---
name: icst-supplementary
description: Use when deciding what material to supply beyond an ICST paper: appendices that count toward the 10 pages, an anonymised replication package, and what the call does not state about a separate supplementary file. Does not shorten the paper for you.
---

# ICST supplementary

## What the 2027 call says

The page limit is 10 pages including all text, figures, tables and appendices, with two further pages for references only. So an appendix is not free space: it counts.

The call does not describe a separate supplementary file with a size cap. What it does describe is the replication package, which is expected at submission, anonymised, and may be consulted by the programme committee to resolve open issues. Read on 2026-12-10.

## What this means for planning

The paper must stand alone. The package supports the claims, and reviewers may or may not open it.

| Stays in the paper | May go in the replication package |
|---|---|
| Approach, setup, headline results, strongest baseline | Raw logs and per-subject outputs |
| Statistical tests and the main failure case | Extra tables for every subject |
| Threats to validity | Scripts, configurations, Docker files |
| Definitions needed to read the results | Long proofs or derivations, with a sketch in the paper |

## A test for what stays in

Ask: if a reviewer reads only the 10 pages, can they decide whether each claim is supported? If not, cut something else to make room.

## Do not use the package to extend the paper

A package that holds analysis the paper depends on works around the page limit, and a reviewer cannot be expected to find it. Keep essential evidence in the paper.

## Anonymity

The package must be anonymised along with the paper. Use an anonymous mirror, strip names and affiliations, and keep all material free of links to your lab or project pages.

## When there is no package

If a paper does not come with a package, the call asks authors to comment on its absence. Do that in a short paragraph, near the evaluation.

## After acceptance

Revise the package for publication, restore names and licences, and consider the artifact evaluation track. The camera-ready date for papers is 18 March 2027.

## Output

```text
[Body self-contained within 10 pages] yes/no [Appendix counted] yes/no
[Package] anonymous / none, absence explained [Essential evidence only in package] no
```

## Reverify each cycle

- Whether the call adds a supplementary upload or changes how appendices count.
