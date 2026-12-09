---
name: ecir-camera-ready
description: Use when preparing an accepted ECIR paper for Springer LNCS: 13 pages plus references, appendices before references, ORCIDs, the signed License to Publish, registration and in-person presentation. Uses the 2027 dates as the template for the cycle.
---

# ECIR camera-ready

## Stated in the 2027 calls

| Item | Rule |
|---|---|
| Camera-ready deadline | 10 January 2027, AoE, upload to EasyChair |
| License | A signed Springer License to Publish uploaded to EasyChair by the same deadline |
| Registration | At least one author, student, member or non-member, with a paid registration by 17 January 2027, AoE; papers without registration are not included |
| Length | 13 pages plus unlimited additional pages for references; appendices count and go before the references |
| Template | The Springer LNCS LaTeX or Word template, following Springer's author instructions |
| ORCIDs | Included in the paper, as Springer encourages |
| Presentation | An author presents in person |
| Signature | The corresponding author signs the Consent-to-Publish on behalf of all authors, and must match the corresponding author marked on the paper |

The extra page is meant to absorb the changes reviewers asked for. Read on 2026-12-09; the dates belong to the closed 2027 cycle, so expect later editions to shift.

## Restore what review removed

- Authors, affiliations and acknowledgements.
- Funding and permanent links in place of anonymous ones.
- Your own technical report, if useful, in the references.
- A persistent identifier for the artifact.

## Apply the reviews

Make the changes you listed after the decision and check each one in the PDF. If the paper is a replicability or resource paper, update the artifact statement so the paper and the release still agree.

## IR-for-Good papers

Keep the theory of change section. If reviewers asked for more on preconditions or negative effects, add it using the extra page.

## Final reading

```bash
pdfinfo camera.pdf | awk '/^Pages/{print "pages " $2}'
pdftotext camera.pdf - | grep -nE '\?\?|TODO|FIXME' || echo "no unresolved references"
pdffonts camera.pdf | awk 'NR>2 && $(NF-4)!="yes"{print "not embedded: "$1}'
```

## Presenter

Name an author who will attend in person. The FAQ said guidelines for presenters would be published later, so watch the programme pages for slot lengths.

## Output

```text
[Pages] <n>/13 plus references [Appendix before references] yes/no
[License signed] yes/no [Registered author] <name> by <date>
[Artifact identifier] <value> [Presenter] <name>
```

## Reverify each cycle

- Camera-ready and registration dates, the page allowance and the licence form.
