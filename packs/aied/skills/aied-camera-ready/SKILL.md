---
name: aied-camera-ready
description: Use when preparing an accepted AIED paper for Springer LNAI: ORCIDs, restoring names, camera-ready by 21 April 2027, one on-site registration per paper and a presenter in Adelaide. Does not state a camera-ready page limit or licence, which the call does not give.
---

# AIED camera-ready

## Stated in the 2027 call

| Item | Rule |
|---|---|
| Camera-ready due | 21 April 2027, 11:59 pm AoE |
| Publisher | Springer Lecture Notes in Artificial Intelligence, a subseries of LNCS |
| ORCIDs | Authors add them to the paper |
| Presentation | Presenters of accepted main-track papers must be on site to present and interact with the audience |
| Registration | One unique on-site author registration per accepted paper |
| Format | Springer proceedings template; follow Springer's policies including the use of AI in authoring |
| Scholarships | Available for researchers who lack funding to attend |

The call does not state a camera-ready page limit, a licence or a copyright form. Wait for the organisers' instructions and do not guess. If your full paper was accepted as a short paper, the short limit of 8 pages including references applies. Read on 2026-12-09.

## Restore what review removed

- Authors, affiliations and ORCIDs.
- Acknowledgements and funding sources.
- The real names of your approaches, frameworks, projects and systems.
- Citations to your own work in the first person where natural.
- Links to the repository and any pre-registration, with names.

## Apply the review

Make the changes you listed after the decision and check each in the PDF. Keep the ethics paragraph and the sample description. If the paper moved from full to short, cut deliberately, and keep the claim and the evidence for it.

## Generative AI

The call requires submissions to follow Springer's policies on the use of AI in the authoring process. Re-read them before the final PDF and add any disclosure they require.

## Registration and travel

Name the presenter and register one author on site. If the presenter cannot travel, ask the programme chairs early, because the call requires on-site presentation. Workshops may run in hybrid formats, but the main track does not say it does.

## Final reading

```bash
pdfinfo camera.pdf | awk '/^Pages/{print "pages " $2}'
pdftotext camera.pdf - | grep -nE '\?\?|TODO|FIXME' || echo "no unresolved references"
pdffonts camera.pdf | awk 'NR>2 && $(NF-4)!="yes"{print "not embedded: "$1}'
```

## Output

```text
[Instructions received] limit, licence, form: <values or not yet>
[Names, ORCIDs, funding restored] yes/no [Repo and pre-registration linked] yes/no
[On-site registration] <name> by <date> [Presenter] <name>
```

## Reverify each cycle

- Camera-ready date, ORCID requirement, registration rule and the Springer AI policy.
