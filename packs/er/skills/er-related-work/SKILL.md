---
name: er-related-work
description: Use when writing related work for an ER submission under double-blind rules: removing self-references and project names, anonymizing code repositories, and comparing with prior modeling languages, methods and tools. Does not search the literature.
---

# ER related work

## What the 2026 call states

"ER 2026 follows a double-blind review process. Authors are therefore asked to remove all identifying information (self-references, acknowledgments, involved research projects, etc.) from the manuscript and use repository anonymization services like https://anonymous.4open.science to anonymize potential source code repositories and online supplementary material." Manuscripts "not properly anonymized" are desk-rejected. Read on 2026-12-15 from https://er2026.org/cfp.html.

The call does not say how to cite your own earlier work. The usual approach is to cite it in the third person and leave it in the reference list, since deleting it hides context from reviewers. That is advice, not a rule quoted from the call.

## What the section must do

| Item | Why |
|---|---|
| Prior modeling languages and methods for the same problem | Reviewers judge novelty against them |
| Their semantics, formalization and tool support | Compare like with like |
| Empirical evidence for prior approaches | Shows what is established |
| Adjacent areas: ontologies, knowledge graphs, databases, model-driven engineering | The call lists them as part of the field |
| Earlier ER and DKE papers on the topic | The conference is a community, and the call invites an extended-version special issue |

## Pitfalls

- A list of papers with no statement of what each lacks.
- Citing yourself as "our earlier work", or naming a lab or project.
- A repository link to a personal account in the body.
- Claiming a gap that a previous ER paper filled.

## Output

```text
[Closest approach per contribution named] yes/no [Own work cited in third person] yes/no
[Repository anonymized] yes/no/n.a. [Project names removed] yes/no
```

## Reverify each cycle

- The anonymization paragraph.
