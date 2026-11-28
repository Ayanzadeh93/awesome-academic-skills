---
name: crypto-review-process
description: Use when reading CRYPTO reviews before any rewrite. Separates a factual error from a preference. Does not draft the response.
---

# CRYPTO: review process

Separate a factual error, missing evidence, and a preference. A score without a reason does not get a new experiment.

Read the current CRYPTO rebuttal or revision rule. Do not assume there is one.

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
[CRYPTO review-process] ready / blocked
[Checked URL] <url or not opened>
[Blocker] <one line or none>
```

## Reverify each cycle

- No page limit is stored. Open the current IACR CRYPTO call. Do not reuse a CCS or Eurocrypt cap from another year.
- Read the current CRYPTO rebuttal or revision rule. Do not assume there is one.
- CRYPTO is not a poster conference unless the year's program says otherwise.
