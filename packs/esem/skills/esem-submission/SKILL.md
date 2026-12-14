---
name: esem-submission
description: Use when auditing the final ESEM PDF and HotCRP entry: LIPIcs format, 17 main pages plus 3, a structured abstract, a Data Availability section after the Conclusion, and double-anonymous text and repositories. Reports blockers. Does not edit the paper.
---

# ESEM submission

## The rule in one paragraph

Submit a PDF in English through HotCRP, formatted to the Dagstuhl LIPIcs author guidelines. The main content may be up to 17 pages. Up to 3 additional pages hold the mandatory Data Availability statement, the mandatory references and optional acknowledgements, for at most 20 pages in total. A structured abstract with the headings Background, Aims, Method, Results and Conclusions is required, and the abstract is registered a week before the paper. Review is double-anonymous. Papers may be desk-rejected without review if they are out of scope, exceed the page limits, violate the anonymity rules or do not follow the formatting and submission instructions, including the Data Availability section.

Call: https://conf.researchr.org/track/eseiw-2026/eseiw-2026-esem---technical-track (2026 call, read 2026-12-10).

## Sweep

Set `A` to the strings that identify you or your project.

```bash
F=paper.pdf; A='Surname1|Surname2|University of X|ToolName|github.com/yourname'
for t in pdfinfo pdftotext pdffonts; do command -v "$t" >/dev/null || { echo "STOP: $t is missing (install poppler). Nothing was checked."; exit 1; }; done
pdfinfo "$F" >/dev/null 2>&1 || { echo "STOP: cannot read $F. Nothing was checked."; exit 1; }
n=$(pdfinfo "$F" | awk '/^Pages/{print $2}')
echo "pages $n"; [ "$n" -gt 20 ] && echo "OVER: more than 20 pages"
pdftotext "$F" - | grep -niE '^ *Data Availability' >/dev/null && echo "ok: Data Availability heading found" || echo "LOOK: no Data Availability heading"
pdftotext "$F" - | grep -niE 'Background[.:]|Aims[.:]|Method[.:]|Results[.:]|Conclusions[.:]' | head -5
pdftotext "$F" - | grep -niE "$A" && echo "LOOK: identifying string"
pdftotext "$F" - | grep -niE 'our (previous|earlier|prior) (work|paper|study)|acknowledg|funded by|supported by|grant (no|number)' && echo "LOOK: identity phrase"
pdfinfo "$F" | grep -E '^Author: +[^ ]' && echo "LOOK: PDF author metadata"
pdffonts "$F" | awk 'NR>2 && $(NF-4)!="yes"{print "not embedded: "$1}'
```

The page test cannot tell where the main content ends. Open the PDF and check that the Conclusion ends by page 17 and that only Data Availability, references and acknowledgements follow.

## What the script cannot see

- Whether the LIPIcs style was modified.
- Names in figures, screenshots and code listings.
- Whether linked artifact repositories are anonymous.
- Whether the Data Availability section sits immediately after the Conclusion and says what the policy asks.

## Form checklist

- Not published elsewhere and not under review elsewhere.
- Abstract registered by the abstract deadline.
- A named author who will register as a full participant and present on site if the paper is accepted.
- No acknowledgements in the anonymous submission.

## Output

```text
[ESEM submission] ready / blocked by <items>
[Pages] main <n>/17, additional <n>/3, total <n>/20
[Template] LIPIcs, unmodified: yes/no [Structured abstract] yes/no
[Data Availability after Conclusion] yes/no [Anonymity] PDF, metadata, repositories: clean or <hits>
```

## Reverify each cycle

- The page limits, the abstract rule and the desk-rejection conditions.
