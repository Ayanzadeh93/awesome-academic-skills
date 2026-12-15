---
name: caise-reproducibility
description: Use when preparing the Artifact Availability and Reproducibility Statement that CAiSE 2027 requests at submission, with anonymised repositories and a plan for archiving. The reviewers take the statement into account. Does not promise a badge, since the call describes none.
---

# CAiSE reproducibility

## What the call says

"Research reproducibility is essential for scientific integrity and further scientific discovery." CAiSE'27 supports rigorous evaluation and sharing of data, code and methodologies. Authors are urged to publicly share all research artifacts, such as datasets, source code and supplementary materials, as part of their submission. "During paper submission, authors are requested to provide an Artifact Availability and Reproducibility Statement, which will be taken into account by the reviewers." Authors are asked to use repository anonymization services such as Anonymous GitHub for source code and online supplementary material. Read on 2026-12-14 from https://caise2027seville.org/calls/papers/.

The call describes no artifact-evaluation committee or badges.

## The statement

Write a short paragraph, in the paper or the form field as the system asks, that answers:

```text
Artifacts: <code, datasets, models, instruments, supplementary documents>.
Availability: <anonymous link now; archive with persistent identifier planned or done>.
Reproducibility: <how to rebuild the results, environment, expected time>.
Restrictions: <what cannot be shared and why, for example privacy, contracts, proprietary components>.
```

If the study involves people, say how consent and anonymisation were handled.

## Prepare the repository

| Item | Practice |
|---|---|
| Anonymisation | A service such as Anonymous GitHub for code and supplementary pages |
| README | How to run, how to regenerate each table and figure, versions, expected time |
| Data | Datasets with licence and provenance, anonymised and curated |
| Instruments | Interview guides, questionnaires and coding schemes |
| Environment | Pinned versions, a container or a lock file |
| Raw results | Logs and tables produced by script |
| Identity | Names removed from history, file headers, paths and notebooks |

## Check

```bash
grep -R -n -i -E 'Surname|University of X|your-lab|github.com/yourname|/home/[a-z]+' . || echo "no identifying string found"
```

## After acceptance

Archive a tagged version in a repository that assigns a persistent identifier, and cite it in the final version.

## Hybrid-intelligence artifacts

If the artifact includes models or knowledge bases, share the model files or training recipe where licences allow, the ontology or rule files, and the prompts for generative components.

## Output

```text
[Artifact Availability and Reproducibility Statement drafted] yes/no
[Anonymous repository live] yes/no [Identity search clean] yes/no
[Restrictions explained] yes/no/n.a. [Persistent archive planned] yes/no
```

## Reverify each cycle

- The statement requirement and any new reproducibility rules.
