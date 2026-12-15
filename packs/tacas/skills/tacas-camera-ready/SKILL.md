---
name: tacas-camera-ready
description: Use when preparing the TACAS 2027 final version due 25 January 2027: LNCS ARCoSS proceedings, gold open access under CC-BY, the data availability statement with DOIs, artifact badges on the title page and registration of an attending author. Does not state a final page limit, which the call does not give.
---

# TACAS camera-ready

## What the call states

- Final version due Monday 25 January 2027 (AoE).
- Proceedings appear in the ARCoSS subline of Springer's LNCS, in gold open access under a CC-BY licence. Copyright remains with the authors.
- The data availability statement is mandatory and goes just before the references, outside the page limit.
- A condition of submission is that, if accepted, one author attends the conference and presents.
- ETAPS 2027 is planned as an on-site conference, 12 to 15 April 2027 for the main conferences.
- If an artifact earns badges, the AEC adds them to the title page of the paper in case of acceptance. The ETAPS badge page asks publishers to use the vector-graphics badge images, never bitmaps.

Read on 2026-12-14 from https://www.etaps.org/2027/cfp, https://etaps.org/2027/conferences/ae-tacas/ and https://etaps.org/about/artifact-badges. The call text read does not state a final-version page limit, so use the instructions that come with the acceptance.

## Checklist

1. Apply every reviewer point you can. Keep the rebuttal promises.
2. Remove the anonymity of a research paper: restore authors, affiliations and acknowledgments.
3. Update the data availability statement with persistent identifiers. The ETAPS badge page says the DOIs for an Available artifact are referenced in this statement.
4. For tool and demo papers, check that the badges awarded on 22 December appear as the instructions require.
5. For research and case-study papers with a voluntary artifact (due 11 January, notified 11 February), decide whether the final version needs a late change for the badge.
6. Run the sweep below.
7. Register an attending author.

## Sweep

```bash
F=final.pdf
for t in pdfinfo pdftotext pdffonts; do command -v "$t" >/dev/null || { echo "STOP: $t is missing (install poppler). Nothing was checked."; exit 1; }; done
pdfinfo "$F" >/dev/null 2>&1 || { echo "STOP: cannot read $F. Nothing was checked."; exit 1; }
pdfinfo "$F" | awk '/^Pages/{print "pages " $2}'
pdftotext "$F" - | grep -nE 'TODO|FIXME|XXX|\?\?' && echo "LOOK: unresolved marker"
pdftotext "$F" - | grep -niE 'data availability' >/dev/null || echo "MISSING: data availability statement"
pdftotext "$F" - | grep -nE '\[\?\]|\(\?\)' && echo "LOOK: unresolved citation"
pdffonts "$F" | awk 'NR>2 && $(NF-4)!="yes"{print "not embedded: "$1}'
```

## Open access and copyright

Gold open access with no article processing charge for the authors specifically, according to the call. Read the licence text in the publication agreement before signing.

## Output

```text
[Final version submitted] yes/no [Anonymity restored for research papers] yes/no
[Data availability statement with DOIs] yes/no [Badges placed as instructed] yes/no/n.a.
[Attending author registered] <name> [Sweep clean] yes/no
```

## Reverify each cycle

- The final-version date, the licence and the badge instructions.
