---
name: itcs-related-work
description: Use when positioning an ITCS paper: significance and place within or outside the field's literature, no omitted or anonymized key references, arXiv ECCC and IACR posting, and the rules on prior, simultaneous and subsequent submissions. Based on the 2027 page. Does not search the literature.
---

# ITCS related work

## What the 2027 page states

- The merits section should include "a discussion of its significance, innovations, and place within (or outside) of our field's scope and literature".
- "Important references should not be omitted or anonymized."
- "Authors should feel free to disseminate their ideas or draft versions of their paper as they normally would. For example, authors may (and are in fact encouraged to) post their papers to arXiv/ECCC/IACR etc."
- "Results published/presented/submitted at another archival conference will not be considered for ITCS. Simultaneous submission to ITCS and to a journal is allowed. Papers accepted to ITCS should not be submitted to any other archival conferences."
- The committee "may consult with journal editors and program chairs of other conferences about controversial issues such as parallel submissions".
- AI policy: authors are accountable for "fabricated content (e.g., 'hallucinatory' references)".

Read on 2026-12-15 from https://itcs-conf.org/.

## Positioning

For a conceptual paper the related-work discussion carries part of the argument. This is advice.

| Item | Say |
|---|---|
| What is known | The closest results, with exact statements |
| What they miss | The limitation your concept, model or technique removes |
| Why it is new | The difference in one sentence, not a list of minor changes |
| Outside the field | Where the idea comes from or applies, if it connects distant areas |
| Relation to earlier versions | Any preprint, workshop talk or earlier paper, so that no reviewer meets it unprepared |

## Prior submissions

- A result already published, presented or submitted at another archival conference is not considered. A presentation that is not archival, such as a talk at a seminar, is a different case, and the page does not list examples. Ask the PC chair if unsure.
- A journal submission can run in parallel.
- Once accepted, do not send the paper to another archival conference.

## Posting versus anonymity

Posting to arXiv, ECCC or the Cryptology ePrint Archive is encouraged and does not conflict with the lightweight double-blind rule. Keep the submitted PDF free of names, affiliations and emails, and cite your own earlier work as you normally would, with the reference present.

## Reference hygiene

```bash
pdftotext paper.pdf - | grep -nE '\[\?\]|\(\?\)' && echo "LOOK: unresolved citation"
```

Check each reference against its source. If a tool helped locate references, check them by hand.

## Output

```text
[Closest results stated exactly] yes/no [Difference in one sentence] yes/no
[Key references present] yes/no [Archival-conference rule checked] yes/no
```

## Reverify each cycle

- The prior, simultaneous and subsequent submission paragraph on the next page.
