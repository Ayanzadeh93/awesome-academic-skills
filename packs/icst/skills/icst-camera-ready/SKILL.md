---
name: icst-camera-ready
description: Use when preparing an accepted ICST paper: the 18 March 2027 camera-ready date, restoring names, the AI disclosure, registration and in-person presentation. Does not state a final page limit or publisher form, which the call does not give.
---

# ICST camera-ready

## Stated in the 2027 call

| Item | Rule |
|---|---|
| Camera-ready date | 18 March 2027, AoE |
| Presentation | At least one author registers and presents; the call expects the conference to be in person |
| Format | IEEE two-column conference format |
| AI use | AI-generated content, including text, figures, images and code, disclosed in an acknowledgments statement identifying tools, sections and extent |
| References | Authors must verify that every reference exists and supports the claim |
| Artifacts | An artifact can be submitted to the Artifact Evaluation track after acceptance |

The call does not state the final page limit, the copyright or licence form, or a registration deadline. Wait for the organisers' instructions and for IEEE's publication steps, and do not guess. Read on 2026-12-10.

## Restore what review removed

- Authors, affiliations and ORCIDs where IEEE asks for them.
- The acknowledgements and funding statements.
- Real names of your tool, project and repository.
- Citations to your preprint, if useful.
- The AI disclosure, now not anonymised if the publisher requires names.

## Apply the revision

If the paper had a major revision, make sure every change promised in the Author Response document appears in the final version. Check each one in the PDF. If extra space is allowed in the final format, use it for what reviewers asked, and not for new results.

## Archive the replication package

Deposit the version used in the paper in an archival repository with a persistent identifier, and cite it. The artifact track's Available badge requires such an archive.

## Reference check

Reference screening applies at submission, and a wrong reference is embarrassing in print. Check each reference again, especially those that came from a tool.

## Registration and presentation

Name the presenter and register. If the presenter cannot travel, ask the programme chairs early, because the call expects in-person attendance.

## Final reading

```bash
pdfinfo camera.pdf | awk '/^Pages/{print "pages " $2}'
pdftotext camera.pdf - | grep -nE '\?\?|TODO|FIXME' || echo "no unresolved references"
pdffonts camera.pdf | awk 'NR>2 && $(NF-4)!="yes"{print "not embedded: "$1}'
```

IEEE's own PDF check may apply, so follow the instructions you receive.

## Output

```text
[Instructions received] limit, form: <values or not yet> [Promised changes] <n/n>
[Names and funding restored] yes/no [AI disclosure correct] yes/no/not used
[Archive id] <identifier> [Registered presenter] <name>
```

## Reverify each cycle

- Camera-ready date, the final format and the attendance rule.
