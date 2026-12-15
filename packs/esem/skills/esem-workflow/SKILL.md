---
name: esem-workflow
description: Use when scheduling an ESEM submission: the mandatory abstract a week before the paper, the notification and camera-ready dates, the Data Availability section that needs time, and the on-site presentation condition. Assigns owners and dates. Does not write sections.
---

# ESEM workflow

## The 2026 calendar

All dates are end of day, Anywhere on Earth. Read on 2026-12-10 from the 2026 technical track call. I found no 2027 call, so use these dates as a pattern, not as a schedule.

| Date (2026) | Step |
|---|---|
| 11 May | Abstract, mandatory |
| 18 May | Paper submission |
| 14 July | Notification (the call marks it as updated) |
| 17 August | Camera-ready |
| 4 to 9 October | ESEIW, Munich |

The abstract is mandatory, a week before the paper, and the call asks for a structured abstract with the headings Background, Aims, Method, Results and Conclusions. Submission is through HotCRP at esem26.hotcrp.com.

## Back-dated plan

| Weeks before the paper deadline | Done by then |
|---|---|
| 14 | Research questions, method and data plan fixed |
| 10 | Data collected or mined, analysis scripts running |
| 7 | Draft in 17 pages, structured abstract written |
| 4 | Replication package in an anonymous repository |
| 2 | Data Availability section drafted, anonymisation sweep |
| 1 | Outside read, PDF checked against LIPIcs |

## Things that need a person

- **Abstract.** One person registers it a week early.
- **Data Availability section.** One person owns it. Its absence may be grounds for desk rejection.
- **Anonymous artifacts.** Linked repositories must omit author names and affiliations too.
- **Presenter.** An accepted technical paper needs at least one author registered as a full, non-student participant by the camera-ready deadline, and presented on site. Otherwise the paper is removed from the proceedings.

## After acceptance

Camera-ready is the date by which the registration condition must be met. Selected strong papers are invited to submit an extended version to a special issue of Empirical Software Engineering.

## Output

```text
[Abstract] <date> [Paper] <date> [Data Availability owner] <name>
[Artifact repository anonymous] yes/no [Presenter, full registration] <name>
```

## Reverify each cycle

- Every date and whether the abstract is still mandatory.
