---
name: icsa-camera-ready
description: Use when preparing an accepted ICSA paper: the 11 January 2027 camera-ready date, IEEE Xplore publication, restoring names, registration and in-person presentation. Does not state a final page limit or copyright form, which the call does not give.
---

# ICSA camera-ready

## Stated in the 2027 call

| Item | Rule |
|---|---|
| Camera-ready date | Monday 11 January 2027, AoE |
| Publication | Accepted papers appear in IEEE Xplore |
| Presentation | At least one author registers and presents in person |
| Author list | No changes after submission |
| Artifact | Accepted papers are expected to come with an artifact for the Artifacts Evaluation track |

The call does not state the final page limit, the copyright or licence form, or the registration deadline. Wait for the organisers' and IEEE's instructions and do not guess. Read on 2026-12-10.

## Restore what review removed

- Authors, affiliations and ORCIDs where IEEE asks for them.
- The acknowledgements and funding statements.
- Real names of your system, project and repository.
- Citations to your preprint, if useful.

## Apply the reviews

Check each reviewer point you promised yourself to address, and find it in the PDF. If more space is allowed in the final format, use it for what reviewers asked for, not for new results.

## The artifact

Accepted papers are expected to come with an artifact. The artifact track opened submissions on 20 December 2026, before camera-ready. Archive the version that matches the paper in a repository with a persistent identifier, and cite it in the paper. The artifact need not be anonymised.

## The IEEE AI-text guidelines

The call requires that the paper follow the IEEE Guidelines for AI-Generated Text. Check the final text against them, since the camera-ready is what gets published.

## Final reading

```bash
pdfinfo camera.pdf | awk '/^Pages/{print "pages " $2}'
pdftotext camera.pdf - | grep -nE '\?\?|TODO|FIXME' || echo "no unresolved references"
pdffonts camera.pdf | awk 'NR>2 && $(NF-4)!="yes"{print "not embedded: "$1}'
```

IEEE's PDF check may apply, so follow the instructions you receive.

## Registration and presentation

Name the presenter and register. If nobody can travel to Sydney, tell the programme chairs early, because the call requires in-person presentation.

## Output

```text
[Instructions received] limit, form: <values or not yet> [Reviewer points applied] <n/n>
[Names and funding restored] yes/no [Artifact archived, id] <identifier>
[Registered presenter] <name>
```

## Reverify each cycle

- Camera-ready date, the final format and the attendance rule.
