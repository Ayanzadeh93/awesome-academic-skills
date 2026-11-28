---
name: crypto-submission
description: Use when auditing a CRYPTO PDF before upload. Checks the live call, the template, and anonymity. Does not write the paper.
---

# CRYPTO: submission

The claim is cryptographic: a definition, a construction, a proof, or an attack on a cryptographic construction. A systems defense that does not make a cryptographic claim belongs at CCS or a security venue.

Format: The format named on that year's CRYPTO page, historically Springer LNCS. Confirm before you build.

Length: No page limit is stored. Open the current IACR CRYPTO call. Do not reuse a CCS or Eurocrypt cap from another year.

Anonymity: Follow the current CRYPTO anonymity rule. Do not leave author names in the review PDF if that call requires anonymity.

Count pages in a viewer. A text extraction cannot see the cap.

Open the current call before acting on a number. If it disagrees with this file, follow the live page.

- https://crypto.iacr.org/
- https://crypto.iacr.org/

## Failure table

| Finding | Result | Fix |
|---|---|---|
| Using another venue's template or a cap from Eurocrypt | The paper is in the wrong format | Rebuild from the call above |
| A claim CRYPTO does not review | Early reject | Move it, or rewrite the claim |
| Identity left in a review file the call says must be anonymous | Anonymity failure | Strip names, grants, and identifying URLs |

## Output

```text
[CRYPTO submission] ready / blocked
[Checked URL] <url or not opened>
[Blocker] <one line or none>
```

## Reverify each cycle

- No page limit is stored. Open the current IACR CRYPTO call. Do not reuse a CCS or Eurocrypt cap from another year.
- Read the current CRYPTO rebuttal or revision rule. Do not assume there is one.
- CRYPTO is not a poster conference unless the year's program says otherwise.
