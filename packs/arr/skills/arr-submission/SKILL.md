---
name: arr-submission
description: Use when uploading a long or short paper to ACL Rolling Review for later commitment to ACL, EMNLP, NAACL, or EACL. Checks the content-page cap, the Limitations section, review mode, the Responsible NLP checklist, and anonymity. Does not commit the paper to a conference.
---

# ARR submission

Use this for the OpenReview upload. Picking ACL, EMNLP, NAACL, or EACL is a later commitment form. Do not treat the conference deadline as the upload deadline until you have opened both calls.

- ARR call: https://aclrollingreview.org/cfp
- Author checklist: https://aclrollingreview.org/authorchecklist
- Responsible NLP checklist: https://aclrollingreview.org/responsibleNLPresearch/

## Format gate

Long papers: 8 pages of content. Short papers: 4. Limitations and an optional ethics section do not count. References do not count. Confirm the current call before you rely on those numbers.

The paper needs a section titled **Limitations**. It sits before the references. It discusses limits only. New experiments, figures, or analysis in that section are grounds for desk rejection, as is leaving the section out.

If you include ethics, the checklist recommends the title **Ethical considerations** so the page count can be checked. Limitations, ethics, references, and appendices stay in the same PDF. Appendices are two-column unless the call's exception for heavy math applies.

Build with the ACL style. The template's review mode has to be on. Run the official ACL pubcheck tool if it is available, and treat its format errors as blockers. Do not edit the style file to win a page.

## Anonymity and the form

The review PDF and the supplement contain no author names, affiliations, or acknowledgements of people and grants. A review acknowledgement may disclose generative AI use only. If there is nothing to disclose, omit acknowledgements.

Self-references that say "we previously showed" identify the authors. Use the third person.

The Responsible NLP checklist is a form. Answer from the paper. A "yes" needs a section pointer. Misleading answers are a desk-reject problem. Do not copy a completed checklist from another project.

If this paper was previously in ARR, link that submission and say what changed. Confirm the current rule before you omit the link.

Say the true preprint status. Do not check "no preprint" and post one anyway.

Every coauthor needs whatever OpenReview profile the current cycle requires. A 2026 ARR policy page required ORCiD and discussed a cap of 20 submissions per author per cycle and 5 as first author. Confirm the cycle. Do not assume the cap is unchanged.

## Desk-reject table

| Finding | Result | Fix |
|---|---|---|
| No section titled Limitations | Desk reject under the current ARR call | Add the section. Do not put new results in it |
| Content past 8 pages (long) or 4 (short), excluding the allowed sections | Desk reject when the call says so | Cut the body. Do not shrink the style |
| Limitations used for extra experiments or figures | Desk reject under the current call | Move that material into the counted pages or delete it |
| Review mode off, or a modified style file | Format rejection | Rebuild from the official template and pubcheck |
| Names, grants, or a non-anonymous code URL | Anonymity failure | Strip them from the PDF and the supplement |
| Responsible NLP checklist answered to look clean | Desk reject if the answers are misleading | Point at the real sections |
| Previous ARR paper not linked, if this cycle requires it | Desk-reject risk | Link it and summarize the changes |
| Uploading straight to the conference | The paper misses review | Submit to the ARR cycle first |

## Output

```text
[ARR] ready / blocked
[Track] long / short
[Content pages] <count> of <cap>
[Limitations] present / missing / contains new results
[Review mode and pubcheck] pass / fail / not run
[Checklist] complete / misleading / missing
[Prior ARR link] not a resubmission / linked / missing
[Commitment venue] decided later: <ACL, EMNLP, NAACL, EACL, or undecided>
[Fix queue] <ordered blockers>
```

## Reverify each cycle

- Long and short caps, and which sections are outside the cap.
- Limitations placement and the ethics title.
- Review mode, appendix columns, and pubcheck.
- Preprint, resubmission, and dual-submission questions on the form.
- OpenReview profile rules and any per-author submission cap.
- The commitment deadline for the target conference. It is not this upload.
