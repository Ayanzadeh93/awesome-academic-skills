---
name: ecir-artifact
description: Use when releasing code, runs, models or data for an ECIR paper: anonymous at review for double-blind tracks, permanent repositories for resource papers, licences and maintenance plans. Does not claim an ECIR badge, which the calls do not describe.
---

# ECIR artifact

## Where artifacts matter at ECIR

ECIR has no artifact evaluation committee or badge programme in the 2027 calls. Do not claim one. Artifacts matter in two tracks by name and as a good habit elsewhere.

| Track | What the call asks |
|---|---|
| Replicability | Upload software to an anonymous repository linked in the paper, or to EasyChair; code and data must be available to reviewers; shared material should be in a permanent repository |
| Resource | The resource must be available to reviewers at review time; strongly encouraged: a permanent URL or repository, freely available code or tools, and documentation, tutorials or examples |
| Others | No requirement stated |

The replicability call refers to the ACM Artifact Review and Badging guidelines for terminology, so use their terms.

## A resource paper's release

Reviewers are asked about novelty, availability, reliability and utility, and impact. Prepare:

- A permanent identifier, not only a project page.
- A licence open enough for academic and industry use.
- Documentation, a loading script and at least one worked example.
- A statement of what the paper claims and what the release contains, so they cannot disagree.
- For data from people, the ethics procedure that was followed.
- A maintenance plan, because the call asks whether the resource will remain useful.
- A note on bias in data, annotations or tool behaviour, which the call encourages.

## A replicability paper's release

Ship the code, the configuration and the run files that produced each table, with a command per table. State the version of each original system you reran, and what you changed.

## Anonymity

Double-blind tracks cannot link a personal repository. Use an anonymous mirror or the EasyChair upload. Resource papers are single-blind and may link openly.

## After acceptance

Tag the version used, deposit it with a persistent identifier, restore names and licences, and cite the identifier in the camera-ready.

## Statement to include

```text
Code and data: <persistent identifier>, version <tag>, licence <name>.
Not released: <items and reason>.
```

The block shows a form, not your facts.

## Output

```text
[Track] <name> [Artifact at review] yes/no, anonymous: yes/no
[Permanent identifier] <service> [Licence] <name>
[Paper and release agree] yes/no
```

## Reverify each cycle

- Whether the calls add an artifact badge or change the replicability upload route.
