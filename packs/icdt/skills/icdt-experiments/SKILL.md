---
name: icdt-experiments
description: Use when presenting ICDT results: precise theorems, proof sketches in the body and full proofs in the marked appendix, plus the AI disclosure rule for proofs, code, datasets and figures. The call mentions no experiments. Lists what to state. Does not prove anything.
---

# ICDT results and evidence

## What the call states

Read on 2026-12-15 from https://edbticdt2027.github.io/contents/ICDT_CFP.html.

- The call asks for results with "a clear emphasis on foundational aspects"; it does not mention experiments or an evaluation section for regular papers.
- Appendix material is read "at the discretion of the program committee".
- AI: "When using Artificial Intelligence in aspects that are directly relevant to the conclusions of the research, the specific use(s) of AI tools must be described in detail in the submission. This includes the creation of artifacts that are directly relevant to the conclusions of the research, such as theoretical conjectures, formal proofs, code, datasets, and charts or figures that rely on the AI tools."
- Database Theory in Action papers "do not need to include novel theoretical contributions".

## State this (advice)

| Item | Detail |
|---|---|
| Problem | The exact decision, counting or enumeration problem and the input measure (data, query, combined complexity) |
| Result | Upper and lower bounds, the model of computation and any assumption |
| Proof | A sketch of the key idea in the body, the full argument in the appendix |
| Tightness | What is open between the bounds |
| Any experiments | Only if they support a claim; then report setup and data |

## Output

```text
[Each theorem has a body sketch] yes/no [Assumptions explicit] yes/no [AI use relevant to conclusions disclosed] yes/no/n.a.
```

## Reverify each cycle

- The AI-use paragraph.
