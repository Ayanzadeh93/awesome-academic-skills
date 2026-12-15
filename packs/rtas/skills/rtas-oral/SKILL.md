---
name: rtas-oral
description: Use when preparing the RTAS talk: in-person presentation by at least one author, no pre-recorded video, papers not presented removed from IEEE Xplore, in Boulder as part of CPS-IoT Week. The pages give no talk length, so the structure is advice. Does not state a duration.
---

# RTAS oral

## What the 2027 pages state

"At least one author of each accepted paper must present the paper in person at RTAS 2027. Papers that are not presented will be removed from the IEEE Xplore digital library proceedings. Pre-recorded video presentations are not permitted." RTAS 2027 is part of CPS-IoT Week, in Boulder, Colorado, 17 to 20 May 2027. The dates table lists a "BP (Brief Presentation) Submission Deadline" of 11 February 2027, but the pages read do not say what a brief presentation is, who submits one or how it relates to the paper talk. Read on 2026-12-15 from https://2027.rtas.org/submission/ and https://2027.rtas.org/cfp/. The pages give no talk length and no slide rules. Take them from the programme and the chairs.

## Structure for a timing-systems talk

This is advice, not a requirement.

| Part | Content | Share of time |
|---|---|---|
| System and requirement | The system in one picture and the timing requirement it must meet | 20 percent |
| Problem | Why the requirement is hard to meet: interference, variability, load | 15 percent |
| Approach | The key mechanism and the guarantee it gives | 30 percent |
| Evidence | Tail latency, deadline misses or the bound against measurement, on the real system or case study | 25 percent |
| Lessons | What a practitioner should take away, and limits | 10 percent |

## Slide rules

- Put the timing property on the slide where the result appears.
- Show distributions and tails, not only averages.
- Label axes and say whether a value is measured or a bound.
- Show the platform once, then keep it off later slides.
- If you show a demo, prepare a fallback, and ask the chairs whether a short clip inside a live talk is acceptable, since the pages forbid pre-recorded video presentations.

## Rehearsal

1. Time the talk aloud against the slot you were given.
2. Cut the approach to the one mechanism that matters if you run over.
3. Prepare answers: which assumptions the bound needs, what changes on another platform, how the tooling affected the measurements.
4. Check the slides on the venue's connector.

## Output

```text
[Presenter registered for in-person] yes/no [Slot length known] <min>
[Timing property on the result slide] yes/no [Tail shown, not only the mean] yes/no
```

## Reverify each cycle

- The programme for the slot, the video rule and the meaning of the BP deadline.
