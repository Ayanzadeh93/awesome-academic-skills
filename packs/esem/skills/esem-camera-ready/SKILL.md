---
name: esem-camera-ready
description: Use when preparing an accepted ESEM paper: camera-ready date, LIPIcs publication with CC BY 4.0, restoring names, the full-participant registration condition and the Data Availability section. Does not state a final page limit, which the call does not give.
---

# ESEM camera-ready

## Stated in the 2026 call

| Item | Rule |
|---|---|
| Camera-ready date | 17 August 2026, AoE, in the 2026 cycle |
| Format | Dagstuhl LIPIcs |
| Registration | At least one author registered as a full, non-student participant by the camera-ready deadline |
| Presentation | On site, by one of the authors |
| Consequence | Failure to meet these conditions removes the paper from the proceedings |
| Data Availability | Mandatory, immediately after the Conclusion |

The call does not state a separate camera-ready page limit or whether extra pages are allowed for the final version. Wait for the instructions you receive, and do not assume extra pages. Read on 2026-12-10.

## What the publisher says

The ESEM 2026 FAQ, https://conf.researchr.org/info/eseiw-2026/dagstuhl-lipics---faq-for-authors, says proceedings are published in the Dagstuhl LIPIcs series. Authors keep their copyright under CC BY 4.0. Each paper gets a DOI, a URN and an ISBN, and is indexed in DBLP, Web of Science, Scopus and Google Scholar. No article processing charges are billed to individual authors. Dagstuhl Publishing follows the COPE guidelines.

## Restore what review removed

- Authors, affiliations and ORCIDs in the form the publisher wants.
- The acknowledgements and funding statements, which belong in the additional pages.
- Real names of your tool, dataset and repository.
- Citations to your preprint, if useful.

## Update the Data Availability section

Replace the anonymous link with the permanent identifier, such as a Zenodo or Figshare DOI, or a stable repository link, and check the README. If part of the data cannot be shared, keep the justification.

## Apply the reviews

Check every reviewer and meta-review point you decided to address, and find it in the PDF. Do not add new results beyond what you can validate.

## Reference check

Check each reference again, especially those that came from a tool, because the final version is archived.

## Registration

Register a full, non-student participant before the camera-ready deadline. A student author alone does not meet the condition.

## Final reading

```bash
pdfinfo camera.pdf | awk '/^Pages/{print "pages " $2}'
pdftotext camera.pdf - | grep -nE '\?\?|TODO|FIXME' || echo "no unresolved references"
pdffonts camera.pdf | awk 'NR>2 && $(NF-4)!="yes"{print "not embedded: "$1}'
```

## Output

```text
[Instructions received] limit: <value or not yet> [Names, ORCIDs, funding restored] yes/no
[Data Availability identifier updated] yes/no [Full-participant registration] <name>
[Presenter on site] <name>
```

## Reverify each cycle

- The camera-ready date, the registration condition and the publisher's instructions.
