---
name: ecml-pkdd-camera-ready
description: Use when preparing an accepted ECML PKDD paper for Springer LNCS: restoring authors, fixed author list, AI declaration, registration and in-person presentation. Does not submit files or set the final page limit.
---

# ECML PKDD camera-ready

## Known from the 2026 call

| Item | Rule |
|---|---|
| Date | Camera-ready 2026-06-20 on the track pages; the same page also prints 2026-06-18, so confirm |
| Publisher | Springer, Lecture Notes in Computer Science |
| Authors | The list submitted with the paper is final. No change at camera-ready |
| Registration | At least one author registered by the early registration deadline |
| Presentation | In person, by an author. Remote, pre-recorded and proxy talks are not allowed |

The 2026 pages do not state the camera-ready page limit. Ask the proceedings chairs or read the instructions mailed with the decision.

## Restore what review removed

- Put author names, affiliations and acknowledgements back, and add funding.
- Replace anonymous links with the permanent repository.
- Cite your own preprint if it exists and is relevant.
- Update the Generative AI declaration so it is still accurate.

## Apply the reviews

List each promised change next to the line that makes it. Check the limit before and after, since the 16-page rule counted references.

## Forms and metadata

The proceedings chairs handle camera-ready files, format and copyright forms; the registration chairs handle invoices and visa letters; track chairs handle schedule requests. The FAQ asks you to contact each once and not the whole list.

Springer usually asks for a signed licence form and an ORCID for authors. Check that the mailed instructions say the same.

## Registration warnings from the FAQ

- A paper cannot be covered by a student registration if that student is the only author registering; use regular registration.
- Single-day workshop registration is not available.
- Poster stands take A1 posters.

## Final reading

```bash
pdfinfo camera.pdf | awk '/^Pages/{print "pages " $2}'
pdftotext camera.pdf - | grep -nE '\?\?|TODO|FIXME' || echo "no unresolved references"
pdffonts camera.pdf | awk 'NR>2 && $(NF-4)!="yes"{print "not embedded: "$1}'
```

## Output

```text
[Authors] same as submission: yes/no [Changes from reviews] <n/n>
[Pages] <n> vs instructed limit <n> [Fonts embedded] yes/no
[Registered] <name> by <date> [Presenter] <name>
[AI declaration updated] yes/no
```

## Reverify each cycle

- Date, page limit, copyright form and registration rules.
