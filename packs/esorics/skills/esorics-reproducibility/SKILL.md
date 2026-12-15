---
name: esorics-reproducibility
description: Use when preparing ESORICS results for others to check: the call states no reproducibility, artifact or disclosure policy, so this lists what to release and what to ask the chairs, including responsible disclosure for attacks. Does not host files.
---

# ESORICS reproducibility

## What the call states

Read on 2026-12-15 from https://easychair.org/cfp/ESORICS-2026.

- The call text read has no reproducibility checklist, artifact track, data-availability statement or responsible-disclosure policy.
- "Authors are obliged to specify the Conflict of Interests at the time of submission. Guidelines are available on the conference webiste." The website was not readable.
- Because the call does not require anonymity, links to code or data may be given, but the call neither asks for nor forbids them.

## What to prepare (advice)

| Item | Aim |
|---|---|
| Code and scripts | Build and run instructions, pinned versions |
| Data | Released, or the reason it cannot be (privacy, license) |
| Attack artifacts | Only after responsible disclosure to affected vendors; state the timeline in the paper |
| Proof or model files | Machine-checkable files if the proof is mechanized |
| Archive | A long-term repository with a DOI |

## Output

```text
[Code/data availability stated] yes/no [Responsible disclosure addressed (attacks)] yes/no/n.a. [Archive with DOI] yes/no
```

## Reverify each cycle

- Whether the call or website adds a reproducibility or ethics section.
