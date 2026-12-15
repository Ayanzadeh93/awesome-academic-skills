---
name: itc-topic-selection
description: Use when deciding whether work fits ITC, the IEEE International Test Conference, which topic and track to name, and whether it is a regular paper, a short industrial practice paper or a poster. Based on the 2027 call and the 2026 call. Does not judge correctness.
---

# ITC topic selection

## What ITC is for

The 2027 call calls ITC "the premier forum for the electronic test of devices, boards, and systems across the full product lifecycle". It invites "the latest advances in test, validation, diagnosis, implementation, and scalability for ICs, boards, and systems, covering cross-domain, test economics, and product lifecycle challenges", and wants "original, unpublished papers on testing and testable design, whether they advance fundamental research or report hands-on industrial experience". The 2027 conference is 10 to 15 October 2027 at the Grand Hyatt San Antonio Riverwalk, Texas. Read on 2026-12-15 from the 2027 call PDF (https://www.itctestweek.org/wp-content/uploads/2026/10/ITC_2027_CFP_v2026Oct10.pdf) and the 2026 call PDF (https://www.itctestweek.org/wp-content/uploads/2025/12/ITC_2026_CFP.pdf). The live call for the next edition wins.

## Topic families in the 2027 call

| Family | Examples |
|---|---|
| Test Methodologies and Technologies | Adaptive test, ATE and probe cards, BIST, boundary scan, DFT and DFM, mixed-signal, memory test and repair, power issues, high-speed I/O and RF, test compression, test generation |
| Industrial Case Study and Application Test | 3D, 2.5D and advanced packaging, SoC and NoC test, hardware security, automotive and IoT, system test, silicon case studies |
| Verification, Debug and Analysis | Pre- and post-silicon verification, silicon debug, diagnosis and defect analysis, data-driven test, yield, test-to-design feedback |
| Emerging Topics | Reliability, emerging defect mechanisms, protocol-aware test, quantum device testing, known-good die economics, new technologies and standards |
| Large AI Systems and Shared Silicon Challenges | AI accelerator, HBM and chiplet test, wafer-scale and system-level test |
| AI for Test Efficiency and Innovation | LLM- and agent-assisted test, AI-driven diagnosis and test flows |
| Co-Packaged Optics and Optical I/O (new for 2027) | Photonic IC test, known-good optical dies, wafer-level photonic probing, fiber-attach yield, optical link and loopback testing, electro-optical co-debug |

## Choose the form

| Form | Length (authors page) |
|---|---|
| Regular paper | 6 to 10 pages including references. The call says "up to 10 pages" |
| Short industrial practice paper | 3 to 5 pages including references |
| Poster | A 2-page proposal in 2027. The 2026 authors page says a 1 to 4 page abstract |

The call says "submissions shorter than 4 pages are rarely accepted".

## Fit check

| Question | Fits ITC if |
|---|---|
| Is test or testable design the subject? | The result concerns detection, diagnosis, validation or design for test |
| Is it original and not at another conference? | "Papers under simultaneous review or already accepted by another conference will be summarily rejected" |

## Output

```text
[Topic family and one or two topics] <list> [Form] regular / short industrial / poster [Not under review elsewhere] yes/no
```

## Reverify each cycle

- The topic list, the new tracks and the length lines.
