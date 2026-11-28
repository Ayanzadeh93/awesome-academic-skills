---
name: crypto-writing-style
description: Use when revising sentences for a CRYPTO reviewer. Puts the claim on the first page. Does not count pages.
---

# CRYPTO: writing style

Lead with the claim this venue reviews. The claim is cryptographic: a definition, a construction, a proof, or an attack on a cryptographic construction. A systems defense that does not make a cryptographic claim belongs at CCS or a security venue.

Do not open with a history of the field. A number in the prose needs a table, a theorem, or a stated source. The page count belongs to `crypto-submission`.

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
[CRYPTO writing-style] ready / blocked
[Checked URL] <url or not opened>
[Blocker] <one line or none>
```

## Reverify each cycle

- No page limit is stored. Open the current IACR CRYPTO call. Do not reuse a CCS or Eurocrypt cap from another year.
- Read the current CRYPTO rebuttal or revision rule. Do not assume there is one.
- CRYPTO is not a poster conference unless the year's program says otherwise.
