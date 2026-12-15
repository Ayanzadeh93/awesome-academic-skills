---
name: esem-reproducibility
description: Use when making an ESEM paper open by default: the mandatory Data Availability section after the Conclusion, open versus partially open artifacts, a permanent identifier, a README and pipeline, and anonymous submission of artifacts. Does not certify results.
---

# ESEM reproducibility

## The policy in the 2026 call

ESEM is open by default. Authors must share the artifacts needed to understand and reproduce the analysis, or give a reasonable justification for not doing so. Read on 2026-12-10 from the 2026 call and its Open Science Policy page, https://conf.researchr.org/info/eseiw-2026/open-science-policy.

## The Data Availability section

Every submission needs a distinct section titled "Data Availability", placed immediately after the Conclusion. It is mandatory, it counts in the additional pages, and its absence may be grounds for desk rejection.

It must describe the availability of the research artifacts: data, code, analysis scripts and notebooks, qualitative protocols, coding schemas and transcripts. It should include the data-processing steps or pipelines and documentation, a README, describing how to run the analysis.

## Two conditions

| Condition | What the policy asks |
|---|---|
| Open artifacts | A permanent, distinct identifier, such as a Zenodo or Figshare DOI, or a stable repository link |
| Partially open artifacts | State what cannot be shared, why (for example an NDA or confidentiality), and what you share instead |

The policy page gives acceptable examples. A positive one names the DOI, the licence and what the package contains. A partial one, for an interview study, shares the protocol, coding schema and anonymised quotes while withholding transcripts, and says how verification access can be requested. A negative one, for an NDA, explains the restriction and offers the methodology in enough detail for conceptual replication.

## What goes in the package

```text
README.md      what it is, how to run the analysis, which output feeds which table
data/          the data you may share, or a description of what you cannot
scripts/       collection, cleaning, analysis, plots
protocol/      survey, interview guide, coding schema, codebook
environment    versions, a container if the analysis is code
LICENSE        for example CC BY for data
```

## Anonymous artifacts

Omit author names and affiliations in the PDF and in linked artifact repositories. The call points to guidelines for submitting tools, data and code while keeping the review double-anonymous. Use an anonymous mirror, strip names from files and metadata and check commit history.

```bash
git log --format='%an <%ae>' | sort -u
grep -RIiE 'surname|university of|lab' . | head
```

## Participants and ethics

If people took part, say how you protected them, whether an ethics board approved the study, and whether re-identification is possible from the data you share.

## After acceptance

Replace the anonymous link with the archived DOI and keep the version that matches the paper. The proceedings are open access and authors keep the copyright under CC BY 4.0.

## Output

```text
[Data Availability section after Conclusion] yes/no
[Condition] open / partially open [Identifier] <DOI or link>
[README and pipeline] yes/no [Repository anonymous] yes/no [Ethics statement] yes/no/not applicable
```

## Reverify each cycle

- The policy page and its examples.
