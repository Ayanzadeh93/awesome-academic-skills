---
name: rtas-supplementary
description: Use when preparing the RTAS supplement: code, data sets, proofs and short demo videos as a PDF or a ZIP of at most 600 MB on HotCRP, no identifying URLs, double-anonymous content and no use to bypass the 11-page limit. Based on the 2027 pages. Does not review the content.
---

# RTAS supplementary material

## What the 2027 submission page states

"Authors may provide additional technical materials (e.g., source code, data sets, proofs, and short demo videos) to reviewers." They are uploaded "as a PDF document or a ZIP archive (maximum 600 MB) through the HotCRP submission system". "To preserve anonymity, please do not include direct URLs to personal websites, GitHub repositories, cloud storage services, or other publicly accessible resources in the paper." The materials "must not give away author identities or affiliations". "Reviewers are encouraged, but not required, to examine supplemental materials. Supplementary materials must not be used to circumvent the paper length limit—the PC chair reserves the right to remove any materials deemed inappropriate under this policy." Read on 2026-12-15 from https://2027.rtas.org/submission/.

## Where each piece goes

| Piece | Place |
|---|---|
| The claim, the timing property, the main evidence | The 11 pages of technical content |
| Long proofs and derivations | Supplement. Keep the proof idea in the paper |
| Extra traces, parameter sweeps, per-task tables | Supplement |
| Code and scripts | Supplement as a ZIP, or an anonymous repository referenced by the system, not a link in the paper |
| Demo video | Supplement, short |

## Rules

- The paper must stand alone. Reviewers may not open the supplement.
- Do not move required technical content into the supplement. The chair may remove it.
- Keep the ZIP under 600 MB. Remove build products and large caches.
- Strip identifying data: author names in file headers, paths with user names, commit authors, git remotes, PDF and video metadata, licence headers that name an institution.
- Do not put a link to a public repository in the paper. Anonymous GitHub repositories are suggested for artifact evaluation, which is separate.

## Check before upload

```bash
# look for identifying strings inside an unpacked supplement
D=supp; ID='Surname|University|@example'   # replace with your own names, affiliations and domains
grep -rniE "$ID" "$D" | head
find "$D" -name .git -o -name '*.pdf' | head
```

Check PDF author metadata with `pdfinfo` for each PDF you include.

## After acceptance

The final paper has up to 12 pages of technical content. The pages do not say whether supplementary material is published. Use the acceptance instructions.

## Output

```text
[Paper complete without supplement] yes/no [Size] <MB>/600 [Identity strings found] none/<list>
[No public links in the paper] yes/no
```

## Reverify each cycle

- The upload mechanism, the size limit and the anonymity wording.
