---
name: foga-camera-ready
description: Use when preparing an accepted FOGA paper: ACM sigconf template with the DOI, ISBN and conference lines from the copyright process, embedded Type 1 or TrueType fonts with no Type 3 (including matplotlib settings), mandatory CCS concepts and keywords, ORCID IDs. Reports blockers. Does not edit.
---

# FOGA camera-ready

## What the call states

Read on 2026-12-15 from the FOGA 2025 paper-submission page, https://naco.liacs.nl/foga2025/submission (camera-ready due 10 July 2025).

- "Formatting must comply with the ACM format requirements using the sigconf template."
- After the ACM copyright form, the `.tex` file must carry the precise DOI and ISBN lines you receive, and the front page must show the conference information. The 2025 pattern was `\acmConference[FOGA '25]{Foundations of Genetic Algorithms XVIII}{August 27 -- 29, 2025}{Leiden, The Netherlands}` with `\acmYear` and `\copyrightyear`.
- "You MUST use Type 1/TrueType fonts for your submission. All fonts must be embedded. Type 3 fonts are NOT acceptable." Matplotlib uses Type 3 by default; set `matplotlib.rcParams['pdf.fonttype'] = 42` and `matplotlib.rcParams['ps.fonttype'] = 42`.
- "CCS Concepts and Keywords are mandatory to be included on the first page."
- Create an ACM-compliant PDF and upload it to Linklings.
- Obtain an ORCID ID for each author to complete publishing.
- Instructions for the camera-ready were "made available in due time", so follow the acceptance email too.

## Sweep

```bash
F=final.pdf
for t in pdfinfo pdftotext pdffonts; do command -v "$t" >/dev/null || { echo "STOP: $t is missing (install poppler). Nothing was checked."; exit 1; }; done
pdfinfo "$F" >/dev/null 2>&1 || { echo "STOP: cannot read $F. Nothing was checked."; exit 1; }
pdfinfo "$F" | awk '/^Pages/{print "pages " $2 " (check the limit in the acceptance email)"}'
pdffonts "$F" | awk 'NR>2 && $(NF-4)!="yes"{print "not embedded: "$1}'
pdffonts "$F" | grep -i 'Type 3' && echo "LOOK: Type 3 fonts are not acceptable"
pdftotext -l 1 "$F" - | grep -niE 'CCS|keywords' || echo "LOOK: CCS concepts or keywords not found on page 1"
pdftotext -l 1 "$F" - | grep -niE "FOGA '2[0-9]|doi|isbn" || echo "LOOK: conference line, DOI or ISBN not found on page 1"
pdftotext "$F" - | grep -nE 'TODO|FIXME|XXX|\?\?' && echo "LOOK: unresolved marker"
pdftotext "$F" - | grep -nE '\[\?\]|\(\?\)' && echo "LOOK: unresolved citation"
```

## Checklist

1. Reviewer points applied.
2. ACM copyright form done and the DOI and ISBN lines pasted in.
3. Names and affiliations restored.
4. CCS concepts and keywords on page 1.
5. ORCID for all authors.

## Output

```text
[FOGA camera-ready] ready / blocked by <items>
[Fonts embedded, no Type 3] yes/no [CCS and keywords on p.1] yes/no [DOI/ISBN lines] yes/no [Pages] <n>
```

## Reverify each cycle

- The camera-ready paragraph and the ACM template version.
