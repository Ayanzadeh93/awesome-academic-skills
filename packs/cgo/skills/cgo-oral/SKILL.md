---
name: cgo-oral
description: Use when preparing a CGO 2027 talk: in-person presentation is encouraged and remote presentation is allowed for authors who cannot travel for reasons beyond their control, in a joint HPCA, PPoPP, CC and CGO audience. Does not state a talk length, which the pages read do not give.
---

# CGO oral presentation

## What the call states

"Authors of papers accepted for CGO 2027 are encouraged to present their work in person." CGO 2027 allows remote presentation of papers if authors cannot travel for reasons beyond their control, for example visa issues. The conference organisation tries to make attendance affordable, with a focus on students from universities in under-represented countries who are paper authors. CGO runs 20 to 24 March 2027 in Salt Lake City, co-located with HPCA, PPoPP and CC. The pages read give no talk length or session format, so read the programme. Read on 2026-12-14 from https://2027.cgo.org/track/cgo-2027-papers.

## Audience

Compiler writers, architects, runtime and HPC researchers and tool builders, many of whom attend the co-located conferences. Start from a concrete code example.

## Structure for a slot of unknown length

| Point | Content |
|---|---|
| Problem | A code or IR snippet that shows the missed opportunity |
| Idea | The analysis, transformation or generator in one picture |
| Evidence | The headline speedup, with the baseline and the machine |
| Cost | Compile-time or memory overhead, and where it does nothing |
| Takeaway | One sentence |

## By type

| Type | Emphasis |
|---|---|
| Standard | The technique and why it works |
| Tool | A short demo or recorded run, installation, documentation and benchmark repository |
| Practical | The experience, what surprised you and what others can reuse |

## Slides

Use IR and code with highlighted lines, one idea per slide, large fonts, plots with labelled axes and the baseline named. Put the artifact link, the archive identifier and the badge on the last slide.

## Remote presentation

If you will present remotely under the call's exception, tell the organisers early, test the platform, and record a backup.

## Rehearsal

Rehearse to the time given. Prepare for: why the baseline is the strongest, how it performs on other hardware, what the compile-time cost is, whether it is upstream, and how to try the tool.

## Output

```text
[Slot length] <from programme> [In person or remote] <which>
[Demo fallback] yes/no/n.a. [Artifact link and badge on last slide] yes/no
[Rehearsal to time] yes/no
```

## Reverify each cycle

- The programme's talk length and the remote-presentation policy.
