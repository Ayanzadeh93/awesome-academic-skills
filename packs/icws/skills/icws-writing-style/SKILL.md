---
name: icws-writing-style
description: Use when writing an ICWS paper: IEEE two-column style on US Letter, page ranges by paper type, five to eight keywords, a clear service contribution, and the AI-content disclosure in the acknowledgments. Does not rewrite the paper.
---

# ICWS writing style

## What the 2026 pages state

- "Language: English. Paper size and format: US Letter; Two-column format in the IEEE style", with LaTeX and Word templates.
- Regular papers: 7 to 10 pages of main content "including all text, footnotes, figures, tables and appendices" plus references. Short papers: 4 to 6 pages, with "factual nontrivial research results". WIP papers: up to 3 pages of "innovative ideas (blue-sky) with promising impact".
- "Number of Keywords: Five to eight keywords for each paper." One single PDF file without embedded videos.
- AI-generated content (text, figures, images, code) "shall be disclosed in the acknowledgments section", naming the AI system and the sections that use it with a brief explanation of the level of use. The call says AI editing and grammar enhancement are common practice and generally need no such disclosure.

Read on 2026-12-15 from https://services.conferences.computer.org/2026/info-for-authors/. Because the submission is double-blind, hold the acknowledgments text out of the anonymous version and add the AI disclosure to the camera-ready, or follow the instruction in the submission system. The page does not say where to put the disclosure in the anonymous version, so this is advice.

## Structure that serves a service paper

| Part | Make visible |
|---|---|
| Problem | The service setting and who is affected |
| Contribution | The method, model or system in one sentence |
| Approach | Interfaces, protocols or agents, with the assumed service model |
| Evaluation | A realistic workload, dataset or benchmark with metrics such as latency, QoS or accuracy |
| Related work | Prior service computing results, not only generic ML work |
| Limits | Where it does not apply |

## Checks

- Keywords: five to eight, including the theme name.
- Pages: main content inside 7 to 10 (regular), 4 to 6 (short) or 3 (WIP), with references extra.
- Figures readable at print size, in a two-column layout.

## Output

```text
[Type and main-content pages] <type> <n> [Keywords 5 to 8] yes/no [Service contribution in one sentence] yes/no [AI disclosure plan] yes/no/n.a.
```

## Reverify each cycle

- The page ranges, the keyword rule and the AI-content paragraph.
