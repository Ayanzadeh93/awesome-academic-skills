---
name: soups-topic-selection
description: Use when deciding whether a study fits SOUPS and which paper type to choose: the human-aspects scope rule, the 2025 topic list, SoK and Replication papers and the sibling posters, lightning talks and workshops. Reports fit. Does not rank ideas.
---

# SOUPS topic and paper-type selection

## What the call states

Read on 2026-12-15 from https://www.usenix.org/conference/soups2025/call-for-papers. The 2026 and later call pages could not be read (the 2026 address returned "Page not found"; the 2026 proceedings page lists the symposium as 24 to 26 August 2026 in Hannover). The rules below are the 2025 call. The live call wins.

- Scope: "All submissions must clearly relate to the human aspects of security or privacy. Papers on security or privacy that do not address usability or human factors will not be considered. Likewise, papers on usability or human factors that do not address security or privacy will not be considered." The chairs decide scope "solely at the discretion of the program committee chairs".
- Methods: "a variety of research methods, including both qualitative and quantitative approaches". Papers are judged "on their scientific quality, overall quality, and contribution to the field".
- Topics include field studies, usability evaluations, longitudinal studies of deployed features, studies of administrators or developers, organizational policy, lessons learned, foundational principles, ethical, psychological, sociological or anthropological aspects, specific domains such as IoT, medical and vulnerable populations, replications and SoK papers.

## Pick the paper type

| You have | Type | Rule |
|---|---|---|
| A new study, system or field result | Technical paper | At most 12 pages excluding acknowledgments, bibliography and appendices |
| A new taxonomy, argument or observation drawn from a mature literature | SoK | Prefix the title "SoK:", tick the SoK box; must be more than a survey |
| A study that confirms, questions or clarifies an influential result | Replication | Prefix the title "Replication:" |
| Early or ongoing results | Poster or lightning talk | Separate calls, see the poster and oral skills |

## Fit test

1. Name the security or privacy question and the human factor in one sentence each. If either is missing the paper is out of scope.
2. Check the topic list for the closest line and say which one you mean.
3. For a replication, say which influential finding you replicate and why it matters. The call says replicating a result "that has already been replicated many times is less valuable", as is an obscure study.

## Output

```text
[Security/privacy question] <text> [Human factor] <text> [Type] technical/SoK/Replication [Closest topic line] <text>
```

## Reverify each cycle

- The scope paragraph, the paper types and the title prefixes.
