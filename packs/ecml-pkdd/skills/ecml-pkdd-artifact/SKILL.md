---
name: ecml-pkdd-artifact
description: Use when releasing code, models or datasets linked to an ECML PKDD paper, both anonymously during review and publicly with the proceedings. Does not claim an artifact evaluation or badges exist.
---

# ECML PKDD artifact

## Position of the conference

The 2026 call encourages releasing data and software, and the Applied Data Science track asks for transparency and reproducibility. It does not describe an artifact evaluation committee or badges. Do not write "artifact evaluated" in the paper or the repository. Treat the release as part of being credible to reviewers and readers.

## During review

- Use an anonymous repository or folder. The call suggests anonymous GitHub or Dropbox style links and warns against links that reveal identity.
- Put the link in the paper only if it does not identify you, and check the double-blind rules for the track.
- Keep what reviewers need small: a README with one command per result and pinned dependencies.

## After acceptance

Publish a public repository, tag the version used for the paper, and archive it where a DOI can be assigned. The call lists Zenodo, figshare, GitHub and others, and says later changes must not make the reported version unreachable.

## Licensing

| Item | Choice to make |
|---|---|
| Code | An open licence, stated in the repository |
| Models | Weights licence and any data restrictions that carry over |
| Data | Source licence, consent terms and what may be redistributed |
| Third-party code | Keep its licence and notices |

If the data cannot be released, publish a schema, a synthetic sample and the scripts that build features. ADS papers may use partial releases or public stand-ins.

## Applied Data Science artifacts

State what was deployed, what was not, and what a reader can run. Deployed systems usually cannot ship, so release the evaluation harness, an anonymised sample and the metric definitions.

## Statements to include

```text
Code: <repository> at tag v1.0 (commit <hash>), licence <name>.
Data: <repository or "not releasable: reason">.
Environment: <file>, tested on <OS, hardware>.
Not released: <items and reason>.
```

The block shows a form, not your facts.

## Output

```text
[Review link anonymous] yes/no [Public release plan] <date>
[DOI archive] <service>/none [Licences stated] yes/no
[Unreleased items] <list with reason>
```

## Reverify each cycle

- The reproducibility wording and any new artifact requirement in the call.
