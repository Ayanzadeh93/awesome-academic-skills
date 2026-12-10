---
name: ecai-reproducibility
description: Use when making an ECAI paper reproducible: anonymous code and data for review, persistent archives after acceptance, no mutable web links, documented generative AI use, and what readers must receive. Does not certify results.
---

# ECAI reproducibility

## What the 2027 call asks

Reproducibility is one of the review criteria. Where it is relevant, the call strongly encourages authors to provide code, data and other artefacts that support the reported results. If a paper is accepted, readers should have access at publication time to substantially the same supporting material that reviewers had, "suitably revised and archived in a persistent repository".

## During review

- Supplementary material may reach 50 MB, must be anonymised, and must not hold information that breaks double-blind review.
- The submitted paper must not rely on mutable web content. Links whose purpose is to add submission material are not permitted during review. A bibliographic or factual link is acceptable only if it does not reveal you.
- Use the upload for code, not an external page you could edit while reviewers read.

## What goes in the bundle

```text
README.md        commands for each table and figure
environment      pinned versions and hardware notes
configs/         all hyperparameters used
data/            or scripts that build the data from public sources
results/         raw outputs behind the tables
LICENSE
```

State seeds and runs. If a result cannot be reproduced exactly, say what tolerance to expect.

## Data and permissions

Say where data came from, the licence and whether personal data is involved. If part cannot be shared, provide a schema, a synthetic stand-in and the scripts, and explain why.

## After acceptance

Archive the version used in the paper in a repository that gives a persistent identifier, and make sure it matches what reviewers saw, apart from revisions. Put the identifier in the camera-ready.

## Generative AI is part of the record

The call says that if a generative AI system forms part of the research methodology or experimental analysis, it must be properly documented. Record the model name and version, prompts or configuration, dates and what was done with the output.

## Common failures

- A repository that needs an account to open.
- A notebook that only runs on the author's machine.
- A figure that cannot be regenerated from the shared results.
- A link in the PDF that points to a personal page.

## Output

```text
[Review bundle] <MB>/50 anonymous: yes/no
[Mutable links] none / <list> [Commands reproduce] <n/n>
[Archive after acceptance] <service> [Generative AI documented] yes/no/not used
```

## Reverify each cycle

- Supplementary size, the mutable-link rule and the archive expectation.
