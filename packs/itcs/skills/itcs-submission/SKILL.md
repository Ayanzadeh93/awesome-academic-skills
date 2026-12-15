---
name: itcs-submission
description: Use when auditing the final ITCS PDF: at least 11 point, single column, no names, affiliations or emails, proofs of all central claims, a merits section in the first 10 pages, a COI declaration and any AI Disclosure at the end. Reports blockers. Does not edit the paper.
---

# ITCS submission

## The rule in one paragraph

Submit through the HotCRP site linked from the ITCS page by 4 September 2026, 04:59pm PDT, after submitting an abstract by 2 September. Use at least 11-point font and a single column, with no other formatting requirement. Names, affiliations and email addresses stay out of the beginning and the body, and author information is uploaded separately. A COI declaration is required on submission. Include clear proofs of all central claims, and put a concise presentation of the merits within the first 10 pages. Substantive use of generative AI is disclosed in an AI Disclosure statement at the end of the paper. Read on 2026-12-15 from https://itcs-conf.org/. The page states no page limit.

## Sweep

```bash
F=paper.pdf; ID='Surname|University|@example'   # replace with your own names, affiliations and domains
for t in pdfinfo pdftotext pdffonts; do command -v "$t" >/dev/null || { echo "STOP: $t is missing (install poppler). Nothing was checked."; exit 1; }; done
pdfinfo "$F" >/dev/null 2>&1 || { echo "STOP: cannot read $F. Nothing was checked."; exit 1; }
echo "pages $(pdfinfo "$F" | awk '/^Pages/{print $2}') (no page limit is stated; the merits belong in the first 10)"
pdfinfo "$F" | grep -iE '^(Author|Creator|Title):'
pdftotext "$F" - | grep -niE "$ID" && echo "LOOK: identity string in the text"
pdftotext "$F" - | grep -nE '[[:alnum:]._-]+@[[:alnum:]-]+\.[[:alpha:]]+' && echo "LOOK: email address in the text"
pdftotext "$F" - | grep -nE 'TODO|FIXME|XXX|\?\?' && echo "LOOK: unresolved marker"
pdftotext "$F" - | grep -nE '\[\?\]|\(\?\)' && echo "LOOK: unresolved citation"
pdftotext "$F" - | grep -n 'AI Disclosure' || echo "note: no AI Disclosure statement found (fine if no substantive AI use)"
pdffonts "$F" | awk 'NR>2 && $(NF-4)!="yes"{print "not embedded: "$1}'
```

An empty `Author:` line is what you want.

## What the script cannot see

- Font size and column layout. Check the class options in the source, such as `11pt`, and look at the PDF.
- Whether the first 10 pages state significance, innovation and place in the literature.
- Whether self-references reveal identity.
- Whether the proofs of all central claims are clear and complete.

## Form checklist

- Not published, presented or submitted at another archival conference.
- Authors and institutions entered separately on the site.
- COI declaration completed.
- Best-student-paper eligibility noted on the submission page if every author is a student who graduated no earlier than 1 January 2026.
- Only humans are listed as authors. Substantive generative-AI use is disclosed, for example "AI Disclosure: We used [Tool Name] to assist with [Brief Description of Use]. The tool materially affected [Sections X and Y]...". Copy-editing alone needs no disclosure.

## Output

```text
[ITCS submission] ready / blocked by <items>
[Font ≥ 11pt, single column] yes/no [Identity strings found] none/<list> [Merits in first 10 pages] yes/no
[COI declared] yes/no [AI disclosure] yes/no/n.a. [Student eligibility noted] yes/no/n.a.
```

## Reverify each cycle

- The formatting sentence, the anonymity paragraph, the COI requirement and the AI policy.
