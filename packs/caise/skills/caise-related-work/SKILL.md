---
name: caise-related-work
description: Use when writing or auditing the related work of a CAiSE paper, positioning against the state of the art as the call requires, citing across IS Engineering subfields to avoid silos and treating the suggested Pastor et al. 2026 article. Does not claim a complete survey.
---

# CAiSE related work

## What the call asks

Submissions "should explicitly position their work within the existing body of research, clearly highlighting its novelty, relevance, and contribution". Papers on specific subfields must place results in the broader IS Engineering context, to engage researchers across areas and avoid silos. Technical papers must describe "the relevant state of the art". The call suggests the 2026 paper "Articulating Information Systems Engineering Research Contributions" (Pastor, Krogstie, Nurcan, Alter, Eder, Franch, Snoeck, Ralyté). Read on 2026-12-14 from https://caise2027seville.org/calls/papers/.

## Map the neighbourhood

CAiSE sits between information systems, software engineering, conceptual modelling, process management and AI. Place the paper in each community it touches.

| Community | What to cite |
|---|---|
| Conceptual modelling and ontologies | Modelling languages, foundational ontologies, model quality |
| Requirements and method engineering | Requirements methods, method and domain engineering |
| Business process management | Modelling, mining, monitoring and automation |
| Architecture and platforms | Cloud, edge, microservices, agents, CPS and IoT |
| AI and data | The ML or symbolic technique and the work that integrates it into IS |
| Information systems research | Design science and sociotechnical theory, for method-oriented and empirical papers |

## Comparison table

| Field | Content |
|---|---|
| Work and year | The nearest approach |
| Problem | Same, subset or superset |
| Approach and evidence | What was built or studied, and how evaluated |
| Gap | One honest line |

Include approaches from outside your own subfield where the problem is shared. That is what the call's anti-silo rule rewards.

## Hybrid intelligence

If the paper uses AI, cite the data-driven and knowledge-driven sides that it combines, and say how your design differs from earlier integrations. For generative AI, cite the technique's own literature, not only application papers.

## Frame the contribution

Use the 2026 article's lens to state what kind of IS Engineering contribution you make, for example a new artifact, a method, a theory or an evaluation, and what the expected real-world impact is. That can be one paragraph in the introduction.

## Self-citation

The review is double-blind. Cite earlier work in the third person.

## Output

```text
[Communities covered] <list> [Nearest approaches compared] <n>
[Cross-subfield positioning] yes/no [Contribution kind stated] yes/no
[Self-citations in third person] yes/no
```

## Reverify each cycle

- The positioning wording on the live call.
