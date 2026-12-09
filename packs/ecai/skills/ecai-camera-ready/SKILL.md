---
name: ecai-camera-ready
description: Use when preparing an accepted ECAI paper for the proceedings: restoring names, ethics concerns, supporting material archive, registration and in-person presentation. Does not state the final page limit or licence, which the organisers announce.
---

# ECAI camera-ready

## Stated in the 2027 call

| Item | Rule |
|---|---|
| Proceedings | Open access. Publisher and licence details "will be announced on the conference website" |
| Attendance | At least one author registers by the author-registration deadline and presents in person; exceptions only in genuinely exceptional circumstances with prior approval from the programme chairs |
| Inclusion | Proceedings inclusion is conditional on meeting the attendance requirement |
| Ethics | Flagged ethical concerns may have to be addressed in the camera-ready |
| Supporting material | Readers should have substantially the same material that reviewers had, archived in a persistent repository |
| Format | Oral, or combined poster and spotlight, assigned independently of quality |

The call does not state the camera-ready page limit, deadline or licence, so wait for the organisers' instructions.

## Restore what review removed

- Authors, affiliations, acknowledgements and funding.
- Permanent links in place of anonymous ones.
- Citations to your own preprint where useful.
- The ethics statement if the programme committee asked for changes.
- An accurate note on generative AI if it is part of the methodology.

## Apply the response

Make the changes you promised in the author response, and check each one in the PDF. If extra pages are allowed, use them for what reviewers asked for.

## Archive the supporting material

Tag the code and data version used, deposit it in a persistent repository, and cite the identifier in the paper. Make sure it still matches the paper.

## Registration and presentation

Register an author by the deadline and name the presenter. If travel is impossible, ask the programme chairs early, with documentation, because only exceptional circumstances are considered.

## Final reading

```bash
pdfinfo camera.pdf | awk '/^Pages/{print "pages " $2}'
pdftotext camera.pdf - | grep -nE '\?\?|TODO|FIXME' || echo "no unresolved references"
pdffonts camera.pdf | awk 'NR>2 && $(NF-4)!="yes"{print "not embedded: "$1}'
```

## Output

```text
[Instructions received] date, page limit, licence: <values>
[Promised changes] <n/n> [Archive id] <identifier>
[Registered] <name> [Presenter] <name> in person: yes/no
```

## Reverify each cycle

- Licence, camera-ready limit, registration deadline and attendance rule.
