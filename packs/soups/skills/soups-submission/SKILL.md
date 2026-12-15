---
name: soups-submission
description: Use when auditing the final SOUPS PDF before upload: the SOUPS template, 12 pages excluding acknowledgments, bibliography and appendices, anonymous title page and metadata, mandatory registration, overlap note and SoK or Replication title prefixes. Reports blockers. Does not edit.
---

# SOUPS submission

## The rule in one paragraph

Register the paper first, then upload a PDF. Use the SOUPS template for Word or LaTeX. The body is at most 12 pages excluding acknowledgments, bibliography and appendices. Reviewing is anonymous: no names or affiliations on the title page or in the body, acknowledgments removed, no text that reveals identity such as a named ethics board, nothing in the PDF metadata, self-references in the third person, and de-identified appendices and figures. SoK papers carry the title prefix "SoK:" and the SoK checkbox, replications "Replication:". Overlap with other submissions needs a note to the chairs. "Submissions that violate any of the requirements below may be rejected without review." Read on 2026-12-15 from https://www.usenix.org/conference/soups2025/call-for-papers (2025 call). The live call wins.

## Sweep

```bash
F=paper.pdf
for t in pdfinfo pdftotext pdffonts; do command -v "$t" >/dev/null || { echo "STOP: $t is missing (install poppler). Nothing was checked."; exit 1; }; done
pdfinfo "$F" >/dev/null 2>&1 || { echo "STOP: cannot read $F. Nothing was checked."; exit 1; }
echo "total pages $(pdfinfo "$F" | awk '/^Pages/{print $2}') (the 12-page limit excludes acknowledgments, bibliography and appendices: count by eye)"
pdfinfo "$F" | grep -iE '^(Author|Creator|Title|Producer):' && echo "LOOK: Author must be empty and Title/Creator must not name you or your institution"
pdftotext "$F" - | grep -niE 'acknowledg' && echo "LOOK: acknowledgments must be removed"
pdftotext "$F" - | grep -nE 'we (previously|have previously)|our (earlier|previous|prior) (work|paper|study)' && echo "LOOK: self-reference not in third person"
pdftotext "$F" - | grep -niE 'university|institute|@[a-z0-9.-]+\.[a-z]{2,}|IRB|ethics (board|committee) of' && echo "LOOK: possible identifying text"
pdftotext "$F" - | grep -nE 'TODO|FIXME|XXX|\?\?' && echo "LOOK: unresolved marker"
pdftotext "$F" - | grep -nE '\[\?\]|\(\?\)' && echo "LOOK: unresolved citation"
pdffonts "$F" | awk 'NR>2 && $(NF-4)!="yes"{print "not embedded: "$1}'
```

## What the script cannot see

- Template compliance and the exact 12-page count.
- Logos and identifying URLs inside screenshots.
- Conflicts of interest entered in the form.
- Whether registration was done on time with an accurate title and abstract.

## Form checklist

- Registered by the registration deadline with all fields filled.
- Conflicts entered with explanation, using the call's definition.
- SoK box ticked if SoK.
- Overlap note sent to the chairs if any.

## Output

```text
[SOUPS submission] ready / blocked by <items>
[Registered] yes/no [Anonymous: body, metadata, appendices] yes/no [Pages excl. refs/appendices] <n> [Prefix] SoK/Replication/none [Overlap note] sent/n.a.
```

## Reverify each cycle

- The format, anonymity and registration lines.
