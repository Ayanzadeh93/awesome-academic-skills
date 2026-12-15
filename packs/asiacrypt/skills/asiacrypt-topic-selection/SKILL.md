---
name: asiacrypt-topic-selection
description: Use when deciding whether a cryptology result fits Asiacrypt, the IACR general conference, and which of its 10 submission areas to choose: MATH, SYM, MPC, FHE, ADV, PQC, ESI, RWC, QNT or THRY. Based on the 2026 call. Does not judge correctness.
---

# Asiacrypt topic selection

## What Asiacrypt takes

The 2026 call solicits "original research papers on all aspects of cryptology" and says that, as a general IACR conference, it wants to be "as inclusive as possible; in particular, a topic for any IACR area conference is a topic for Asiacrypt". Asiacrypt 2026 is the IACR conference in Hong Kong, 7 to 11 December 2026, with Springer LNCS proceedings. Read on 2026-12-15 from https://asiacrypt.iacr.org/2026/ (call for papers and paper submission pages). The 2026 cycle is closed. Where this pack says "the call", it means the 2026 call, and the next edition's call wins.

## The 10 areas

The submission form asks for the best-fit area. The page says to choose "the one that is the most specific" when several apply.

| Code | Area as the page words it |
|---|---|
| MATH | Advanced mathematical tools for cryptography |
| SYM | Symmetric-key cryptography |
| MPC | Secure multi-party computation and related topics |
| FHE | Fully-homomorphic encryption and related topics |
| ADV | Advanced cryptographic primitives (not MPC or FHE) |
| PQC | Post-quantum cryptography (not MPC, FHE, or ADV) |
| ESI | Efficient and secure hardware/software implementations |
| RWC | Real-world cryptography (not ESI) |
| QNT | Quantum cryptography and cryptanalysis |
| THRY | Theoretical foundations and information-theoretic cryptography (not ADV or QNT) |

The parentheses are part of the page's routing: a lattice-based FHE scheme goes to FHE, not PQC, and a zero-knowledge protocol for MPC goes to MPC, not ADV.

## Fit check

| Question | Fits Asiacrypt if |
|---|---|
| Is it cryptology of any IACR flavor? | It would be in scope at Crypto, Eurocrypt, CHES, TCC or PKC, which the "any IACR area conference" sentence admits |
| Is the central result verifiable by a reader in the review window? | Yes. The call says papers "are likely to be rejected if the program committee is unable to verify the results within the short review timeframe" |
| Can a non-expert follow what was achieved? | The introduction "should summarize the contributions of the paper at a level understandable for a non-expert reader" |
| Is it new work? | It is not a substantial duplicate of something published or submitted in parallel to a venue with published proceedings |

## Output

```text
[Area code] <one of MATH/SYM/MPC/FHE/ADV/PQC/ESI/RWC/QNT/THRY> [Why this and not the neighbouring area] <one sentence>
[Verifiable within the review window] yes/no [Not a duplicate or parallel submission] yes/no
```

## Reverify each cycle

- The list of areas and their parenthetical routing, the dates and the duplicate-submission paragraph on the next call.
