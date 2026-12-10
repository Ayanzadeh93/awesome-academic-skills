---
name: seams-camera-ready
description: Use when preparing an accepted SEAMS paper: the 29 January 2027 camera-ready date, IEEE and ACM digital library publication, restoring names, ORCIDs and the human-participants declaration. Does not state a final page limit or copyright form, which the call text read here does not give.
---

# SEAMS camera-ready

## Stated in the 2027 call

| Item | Rule |
|---|---|
| Camera-ready date | 29 January 2027, AoE |
| Publication | IEEE and ACM digital libraries |
| ORCIDs | Required |
| Human participants | ACM policy declaration required |
| GenAI | Disclosed, except for grammar-style editing |
| References | Hallucinated or fabricated references lead to desk rejection |
| Artifacts | Separate track with badges |
| Distinguished papers | Invited to a TAAS special issue |

The call text read here did not state the final page limit, the copyright or licence form, the registration deadline or the presentation format. Wait for the organisers' instructions and do not guess. Read on 2026-12-10.

## Restore what review removed

- Authors, affiliations and ORCIDs.
- The acknowledgements and funding statements.
- Real names of your system, project and repository.
- Citations to your preprint, if useful.

## Apply the reviews

If the paper had a revision, make sure every change promised in the response letter appears in the final version. Check each in the PDF. If extra space is allowed, use it for what reviewers asked for, not new results.

## Template check

The paper used the IEEE conference format, `IEEEtran` with the conference option. The final format may differ, since both IEEE and ACM digital libraries publish the paper. Use whatever template the organisers send.

## Reference check

A fabricated reference is grounds for desk rejection at review, and a wrong one is embarrassing in print. Check each reference again, especially those that came from a tool.

## The artifact

Archive the version used in the paper in a repository with a persistent identifier and cite it. The separate artifact track will have its own dates.

## Final reading

```bash
pdfinfo camera.pdf | awk '/^Pages/{print "pages " $2}'
pdftotext camera.pdf - | grep -nE '\?\?|TODO|FIXME' || echo "no unresolved references"
pdffonts camera.pdf | awk 'NR>2 && $(NF-4)!="yes"{print "not embedded: "$1}'
```

## Output

```text
[Instructions received] template, limit: <values or not yet> [Promised changes] <n/n>
[Names, ORCIDs and funding restored] yes/no [Declarations and GenAI statement] yes/no
[Archive id] <identifier>
```

## Reverify each cycle

- Camera-ready date, the final template and the presentation rule.
