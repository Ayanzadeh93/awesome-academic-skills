---
name: icst-artifact
description: Use when preparing an artifact for the ICST 2027 Artifact Evaluation track, open only to authors of accepted research papers: IEEE Artifact Available and Artifact Reviewed badges, Docker or VM images, the archival repository, the README sections and the two-page abstract. Does not promise a badge.
---

# ICST artifact

## The track

The ICST 2027 Artifact Evaluation track promotes, shares and catalogues the research artifacts of accepted papers. Only authors of papers accepted to the 2027 Research track can submit candidate artifacts. Papers get the IEEE Artifact Available and Artifact Reviewed badges if their artifacts meet the criteria. Review is single-anonymous, with author and programme committee discussion enabled during the review period. Read on 2026-12-10.

The call marked its dates as tentative: artifact submission 19 March 2027, review 22 March to 9 April 2027, author notification 16 April 2027, all AoE.

## Badge criteria

| Badge | Criteria |
|---|---|
| Artifact Available | The artifact is in a publicly accessible archival repository, with a DOI or link to it, and is documented at least with a README explaining each file |
| Artifact Reviewed | The artifact is documented, consistent, complete and exercisable, with evidence of verification and validation, and is structured so that reuse and repurposing are facilitated |

Applying for Reviewed automatically considers you for Available.

The four terms: documented (an inventory and enough description to exercise it); consistent (relevant to the paper and contributing to its main results); complete (all components relevant to the paper, with proprietary parts documented and proxies for proprietary data included); exercisable (scripts and software run and the data can be accessed and manipulated).

## Prepare

Executable artifacts need an installation package an average computer science professional could build, install and run in reasonable time. The call says that if installation and configuration take more than 30 minutes, the artifact is unlikely to be accepted. Vet it on a clean machine and use a Docker image or VirtualBox VM. If the artifact needs special tools or non-trivial software, provide a VirtualBox VM image.

Non-executable artifacts, such as data and documents, can be one package file.

## Make it available

Use an archival repository such as Software Heritage, Figshare or Zenodo. Platforms that do not guarantee long-term archival, GitHub for now, generally do not qualify, although open source software with five or more years of regular updates and formal releases that generate a DOI on Zenodo is considered.

## Document it

In the archival repository include: a copy of the accepted paper with the link to the repository; a LICENSE (open source for executables, open data licence for data, and public availability for the Available badge); and a README with Purpose (including the badges you claim and why), Provenance, Data, Setup (hardware and software), and Usage.

Usage must include a basic example to test the installation, a low-cost option, and detailed commands to reproduce the main results. If the artifact needs a paid service, such as an LLM API, provide a low-cost way to exercise it, for example a small representative subset.

## Submit

Register in HotCRP by submitting a two-page abstract with the paper title, the purpose, the badges you claim, the skills the reviewer needs and where to get the artifact. Reviewers may contact you during review about installation problems.

## Output

```text
[Badges claimed] Available / Reviewed [Archive and DOI] <service, id>
[Install under 30 min on a clean machine] yes/no [README sections complete] yes/no
[Low-cost option] yes/no/not needed [Two-page abstract] done/not done
```

## Reverify each cycle

- Dates, badge names and which platforms count as archival.
