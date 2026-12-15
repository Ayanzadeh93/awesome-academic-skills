---
name: disc-writing-style
description: Use when drafting or revising a DISC paper so the first 15 pages carry the contribution, the claims are stated precisely, self-references stay in the third person and the text serves both a broad audience and experts. Based on the 2026 call. Does not write the proofs.
---

# DISC writing style

## What the call asks the paper to do

The 2026 call says a submitted paper "should clearly motivate the importance of the problem being addressed, discuss prior work and its relationship to the paper, explicitly and precisely state the paper's key contributions, and outline the key technical ideas and methods used to achieve the main claims". It should be accessible to a broad audience and have sufficient detail for experts. Read on 2026-12-15 from https://www.disc-conference.org/wp/disc2026/call-for-papers/.

## Structure around the 15-page window

For regular papers the initial 15 pages, excluding the title page and a table of contents, "should contain a clear presentation of the merits of the paper", including importance in the context of prior work and "the key technical and conceptual ideas". Illustrative figures are encouraged. Material after those pages is read at the committee's discretion, so do not put a main idea there.

| Part | Content |
|---|---|
| Introduction | Problem, why it matters, the model, the result in one theorem-style statement |
| Contributions | Numbered list that matches the theorems |
| Technical overview | The idea behind each result, with a figure or an execution diagram |
| Core section | The one argument a reader must see to believe the result |
| Rest | Full proofs and details, after page 15 if needed |

## Precision rules

- State the model before the result: synchrony, failures, communication, knowledge, resources.
- State each bound with its quantifiers and the assumptions it needs.
- Say what is new compared with the closest prior bound or protocol.
- Define each symbol once and keep it.
- Use "we prove" for proofs and "we show experimentally" for measurements.

## Anonymity in the prose

Refer to your own earlier work in the third person: "We build on the work of X", not "our previous work". The call gives this exact example. Do not weaken the paper to hide identity, and do not omit or anonymize important references.

## Brief announcements

The same rules apply with 5 pages in place of 15. The title starts "Brief Announcement: ", and the text may refer to the full version in the bibliography.

## Generative AI

If generative AI helped create new content, the call requires explicit and full disclosure. See `disc-submission`.

## Output

```text
[Contributions listed and matched to theorems] yes/no [Model stated first] yes/no
[Merits fit in 15 pages] yes/no [Self-references in third person] yes/no
```

## Reverify each cycle

- The page window, the audience wording and the anonymity paragraph.
