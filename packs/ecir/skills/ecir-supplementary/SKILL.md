---
name: ecir-supplementary
description: Use when deciding what ECIR submissions may carry beyond the page limit: appendices that count, references that do not, anonymous artifact repositories and the absence of a separate supplementary file in the calls. Does not shorten the paper for you.
---

# ECIR supplementary

## What the calls say

The 2027 calls do not describe a separate supplementary file with its own size cap. They say the opposite about appendices: appendices count toward the page limit, and authors should put them before the references. References are the only unlimited part, for full papers.

Because of that, treat the paper as self-contained. If a result matters to a claim, it goes inside the page limit.

## Where extra material may live

| Material | Where it can go |
|---|---|
| Code and run files | An anonymous repository linked in the paper, or the EasyChair upload, where the track allows it |
| A resource | A permanent repository, available to reviewers at review time |
| Long proofs, extra tables | Inside the page limit, as an appendix before the references |
| Per-query results | The repository, with a one-line pointer in the paper |

Read the track's call before relying on a link. The replicability call explicitly permits an anonymous repository or an EasyChair upload. The full-paper and short-paper calls do not mention either, so do not assume reviewers will read material outside the paper.

## A test for what stays in the paper

Ask: if a reviewer reads only the PDF, can they decide whether each claim is supported? If not, move the missing item in and push something else out.

| Stays in the paper | May move to a repository |
|---|---|
| Method, assumptions, headline results, strongest baseline | Raw run files and logs |
| Significance tests and the main failure case | Full per-dataset tables |
| Limits that change how to read the results | Configuration files |

## Anonymity in files

```bash
du -h artifacts.zip
unzip -l artifacts.zip | awk '{print $4}' | head -50
git log --format='%an <%ae>' | sort -u
pdfinfo appendix.pdf | grep -E '^(Author|Title|Creator)'
```

- Strip names from file names, commit metadata and PDF properties.
- Use an anonymous mirror, not a personal account.
- Resource papers are single-blind, so named links are allowed there.

## After acceptance

The camera-ready allows one extra page, and the call says it is to absorb reviewer changes. Use it for what reviewers asked, not for new results.

## Output

```text
[Paper self-contained] yes/no
[Appendix inside page limit, before references] yes/no
[Artifact link] anonymous / upload / named (resource) / none
```

## Reverify each cycle

- Whether any call adds a supplementary file or changes how appendices count.
