---
name: sdm-reproducibility
description: Use when preparing SDM results for repeatability: the call copy has no code or data policy, requires enough method detail when LLMs are used, and makes authors responsible for the originality and correctness of the paper. Does not host files.
---

# SDM reproducibility

## What the call states

Read on 2026-12-15 from the SDM'26 call for contributions as posted by the SIAM SDM publicity chairs on 30 March 2026 to the IFI-CI-Event mailing list (https://lists.tu-clausthal.de/pipermail/ifi-ci-event/Week-of-Mon-20260330/009649.html). The official siam.org call page could not be read from this environment, so this is a copy of the call, not the page itself. The next edition's call wins.

- The call copy has no code-release, data-availability or artifact rule.
- For methods involving LLMs: "sufficient details on the methodology and implementation to ensure transparency and reproducibility".
- "Authors will be required to disclose the use of LLMs in the paper submission form."
- Triple-blind review means links to code or data must be anonymous in the submission.

## Checklist (advice)

| Item | Aim |
|---|---|
| Code | Anonymous repository link or described fully in the paper |
| Data | Public sources, or a description enough to rebuild |
| Settings | Hyperparameters, seeds, hardware |
| Claims | Each table or figure maps to a script |
| LLM use | Disclosed in the form and described if part of the method |

## Output

```text
[Anonymous code or full description] yes/no [Settings stated] yes/no [LLM disclosure in form] yes/no/n.a.
```

## Reverify each cycle

- Whether the call adds a reproducibility checklist.
