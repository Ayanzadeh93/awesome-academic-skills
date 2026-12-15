---
name: dsn-reproducibility
description: Use when making a DSN paper reproducible: the call's expectation of enough detail in every paper, the open-science policy, the declaration of artifact intent at submission, and what to archive on Zenodo or Figshare. Does not run the artifact.
---

# DSN reproducibility

## What the 2027 call states

- "Independently of the paper category, we expect all papers to provide enough detail to enable the reproducibility of their experimental results and encourage authors, whenever possible, to make both the artifacts and datasets related to the paper publicly available."
- Open-science policy: after acceptance authors are encouraged "to make all research results accessible to the public and ensure, if possible, that empirical studies are reproducible". DSN "actively supports the adoption of open source and open data principles". "Sharing research data is not mandatory for submission or acceptance."
- At submission authors "must indicate whether they intend to submit an artifact for their submission, and the type of artifact (code, dataset, or both)". The answer is not binding, and artifact information is not shared with the research-track PC.
- Artifacts must be archived on Zenodo or Figshare with a DOI. GitHub alone is not accepted.

Read on 2026-12-15 from https://dsn2027-berlin.github.io/call-for-contributions/ and https://dsn2027-berlin.github.io/call-for-artifacts/.

## What the paper itself must hold

| Item | In the paper |
|---|---|
| Setup | Hardware, software versions, configuration |
| Fault or attack injection | Tool, parameters, number of runs |
| Data | Source, size, preprocessing, and the license or access rule |
| Metrics | Definitions and how they are computed |
| Limits | What cannot be reproduced and why (for example proprietary field data) |

## Before acceptance

1. Keep scripts, configs and raw results under version control from the first experiment.
2. Decide which parts can be public. Sharing is optional.
3. Draft the README and a minimal working example now. The artifact call asks for one.
4. Plan a shortcut for long runs. The call says a large fault-injection campaign should come with a sampled subset that evaluators can run in reasonable time.

## Output

```text
[Detail sufficient to repeat each experiment] yes/no [Artifact intent declared on the form] none/code/data/both
[Public parts decided] yes/no [Short-run subset planned] yes/no/n.a.
```

## Reverify each cycle

- The reproducibility sentence, the open-science paragraph and the artifact hosting rule.
