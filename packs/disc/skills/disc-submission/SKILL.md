---
name: disc-submission
description: Use when auditing the final DISC PDF: lipics-v2021 with the anonymous option, no names, affiliations or emails, the 15-page window or 5 pages for a brief announcement, conflicts declared and any AI disclosure. Reports blockers. Does not edit the paper.
---

# DISC submission

## The rule in one paragraph

Submit an English PDF through HotCRP (https://disc26.hotcrp.com for 2026), prepared with `\documentclass[a4paper,anonymous,USenglish]{lipics-v2021}`. The PDF must have no author names, affiliations or email addresses. Contact information is entered in the submission metadata. Regular papers have no page limit, but the initial 15 pages excluding the title page and a table of contents must carry the merits, with full proofs in the submission. Brief announcements use 5 pages in place of 15 and a title starting "Brief Announcement: ". Papers that do not conform "will be rejected without consideration". Read on 2026-12-15 from https://www.disc-conference.org/wp/disc2026/call-for-papers/.

## Sweep

```bash
F=paper.pdf; ID='Surname|University|@example'   # replace with your own names, affiliations and domains
for t in pdfinfo pdftotext pdffonts; do command -v "$t" >/dev/null || { echo "STOP: $t is missing (install poppler). Nothing was checked."; exit 1; }; done
pdfinfo "$F" >/dev/null 2>&1 || { echo "STOP: cannot read $F. Nothing was checked."; exit 1; }
echo "pages $(pdfinfo "$F" | awk '/^Pages/{print $2}') (the 15-page window excludes title page and table of contents)"
pdfinfo "$F" | grep -iE '^(Author|Creator|Title):'
pdftotext "$F" - | grep -niE "$ID" && echo "LOOK: identity string in the text"
pdftotext "$F" - | grep -nE '[[:alnum:]._-]+@[[:alnum:]-]+\.[[:alpha:]]+' && echo "LOOK: email address in the text"
pdftotext "$F" - | grep -nE 'TODO|FIXME|XXX|\?\?' && echo "LOOK: unresolved marker"
pdftotext "$F" - | grep -nE '\[\?\]|\(\?\)' && echo "LOOK: unresolved citation"
pdffonts "$F" | awk 'NR>2 && $(NF-4)!="yes"{print "not embedded: "$1}'
```

An empty `Author:` line is what you want. The grep is a guide: open the PDF and read the first page, the acknowledgements and the footers.

## What the script cannot see

- Whether the first 15 pages hold the contribution rather than only the setup.
- Whether self-references are in the third person.
- Whether the AI disclosure is present when needed.
- Whether conflicts of interest were declared in the form.

## Form checklist

- Original, and not concurrently submitted to other journals or conferences with proceedings (regular papers).
- Author contact data entered in the metadata, not in the PDF.
- Conflicts of interest declared: family or close friend; advisor or advisee (no time limit); postdoc or undergraduate mentor or mentee within five years; same affiliation; alleged harassment; frequent collaborators or co-authors within two years.
- Generative AI used to create new content is disclosed, for example "AI Disclosure: We used [Tool Name] to assist with ...".
- Only humans are listed as authors.
- Ready to review one non-conflicted submission if the PC asks.

## Output

```text
[DISC submission] ready / blocked by <items>
[Type] regular / brief announcement [Anonymous class option] yes/no [Identity strings found] none/<list>
[15 pages carry the merits] yes/no [Conflicts declared] yes/no [AI disclosure] yes/no/n.a.
```

## Reverify each cycle

- The class options, the page window, the conflict list and the AI policy.
