---
name: rtas-related-work
description: Use when writing related work and checking prior publication for an RTAS paper: original work only, workshop extensions with a DOI needing at least 30 percent new technical material and disclosure, anonymity of self-citations, and positioning against timing-aware work. Does not search the literature.
---

# RTAS related work

## What the 2027 pages state

- "Papers submitted to RTAS 2027 must describe original work that has not been previously published or concurrently submitted elsewhere."
- "Papers extending previously published workshop papers are welcome. If the workshop paper has a digital object identifier (DOI), the RTAS submission must contain at least 30% new technical material. Authors must disclose the corresponding workshop publication in the submission form."
- "Plagiarism, duplicate publication, and concurrent submission are serious violations of publication ethics and may result in rejection of the submission and other actions in accordance with IEEE policies."
- Papers follow the TCRTS Double-Anonymous Submission Requirements and the Policy FAQ, which the pages link to. This skill has not read them.

Read on 2026-12-15 from https://2027.rtas.org/submission/. The scope paragraph on https://2027.rtas.org/cfp/ is also used.

## Positioning

For each closest work, say what timing property it provides and under which assumptions. This is advice.

| Axis | State |
|---|---|
| Timing property | Hard deadline, probabilistic, statistical bound, measured latency, isolation |
| Method | Analysis, measurement, enforcement or verification |
| Platform and model | Task model, hardware, operating system, workload |
| Guarantee | What holds, and for what input |
| Gap | What the earlier work does not give and this paper does |

Do not compare only average performance. The call says work that "makes a system run faster on average is not in scope", so compare on the property the paper claims.

## Prior versions

If the paper extends a workshop paper with a DOI, compute the new technical material honestly, state it in the submission form and mark in the paper what is new. If the earlier version has no DOI, the 30 percent rule is not stated by the pages, but disclosure is still sensible. Ask the chairs.

## Self-citation

Follow the TCRTS anonymity requirements for citing your own work. Do not cite your own work in a way that reveals identity, and do not omit a reference a reader needs. Check the requirements for the exact wording.

## Reference hygiene

```bash
pdftotext paper.pdf - | grep -nE '\[\?\]|\(\?\)' && echo "LOOK: unresolved citation"
```

Verify every reference against its source, and disclose generative-AI help in the Acknowledgments.

## Output

```text
[Timing property compared for each close work] yes/no [Workshop version disclosed] yes/no/n.a.
[New material share] <percent>/30 [Self-citations anonymised per TCRTS] yes/no
```

## Reverify each cycle

- The originality rule, the percentage and the anonymity requirements.
