---
name: disc-related-work
description: Use when writing the related-work discussion of a DISC paper: positioning against prior bounds and protocols, third-person self-citation, no anonymized key references, verified references and a brief announcement that points to its full version. Based on the 2026 call. Does not search the literature.
---

# DISC related work

## What the call requires

The 2026 call asks the paper to "discuss prior work and its relationship to the paper". Under anonymity it says that references to your own related work are allowed in the third person, and that "important references should not be omitted or anonymized". Under the AI policy, authors are accountable for "fabricated content (e.g., 'hallucinatory' references or fabricated data)". Read on 2026-12-15 from https://www.disc-conference.org/wp/disc2026/call-for-papers/.

## Positioning

Distributed-computing results are compared by model and by bound. For each closest work state:

| Item | Say |
|---|---|
| Model | Same or different synchrony, failure and communication assumptions |
| Problem | Same or weaker or stronger specification |
| Result | Upper bound, lower bound, impossibility or measured behaviour |
| Gap | Exactly what is open after that work and what this paper closes |

A table that lines up models and bounds is usually clearer than prose. This is advice, not a call requirement.

## Self-citation without losing the reference

- Cite your earlier paper by its normal reference and describe it in the third person.
- Do not replace it with "[anonymous]" if the paper needs it to be understood.
- If the work is an arXiv posting of the same submission, the relaxed double-blind rule permits it. Do not cite it as if it were independent evidence.

## Prior publication

A regular paper must report original research not previously published and not concurrently submitted to other journals or conferences with proceedings. A brief announcement may describe work presented elsewhere. If the result has a workshop version, say what is new.

## Brief announcements

A brief announcement may cite the full version in its bibliography. The call does not say how that full version should be anonymised, so ask the PC chair if the identity would be revealed.

## Reference hygiene

```bash
# every cited key resolved, none left as '?'
pdftotext paper.pdf - | grep -nE '\[\?\]|\(\?\)' && echo "LOOK: unresolved citation"
```

Check each reference against its source. Do not trust a tool-generated bibliography entry.

## Output

```text
[Closest works listed with model and bound] <n> [Gap stated] yes/no
[Self-references third person] yes/no [Key references kept] yes/no [All references verified] yes/no
```

## Reverify each cycle

- The anonymity paragraph and the AI-policy wording on the next call.
