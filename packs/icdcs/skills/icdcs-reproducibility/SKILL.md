---
name: icdcs-reproducibility
description: Use when preparing ICDCS results for repeatability: the call encourages an anonymised repository link with all source code, scripts and data, and states no checklist or evaluation. Says what to include and how to keep it anonymous. Does not host files.
---

# ICDCS reproducibility

## What the call states

Read on 2026-12-15 from the ICDCS 2026 call for papers (https://icdcs2026.icdcs.org/calls/call-for-papers/) and the conference site (https://icdcs2026.icdcs.org/). These are the 2026 rules for the 46th ICDCS (Seoul, 22 to 25 June 2026); the ICDCS 2027 call could not be read from this environment. The next edition's call wins.

- "To encourage reproducibility, we encourage the authors, whenever it is possible, to include in their paper a link to an anonymised GitHub repository with all source code, scripts and data needed for the reproduction of their results."
- The call states no reproducibility checklist, badge, deadline or evaluation committee.
- Review is double-blind, so the link must not reveal who you are.

## Checklist (advice)

| Item | Detail |
|---|---|
| Code | The system and the benchmark drivers |
| Scripts | One entry point that builds, deploys and runs each experiment |
| Data | Traces or generators, with licences |
| Environment | Versions, container image or setup, hardware needs |
| Seeds and configs | The exact configuration behind each reported number |
| Anonymity | No names, institution, cluster hostnames or commit history that identifies you |

## Output

```text
[Anonymised repository link in paper] yes/no [One-command rerun] yes/no [Identity removed from repo] yes/no
```

## Reverify each cycle

- Whether the call adds a reproducibility or artifact requirement.
