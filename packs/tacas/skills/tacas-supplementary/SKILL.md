---
name: tacas-supplementary
description: Use when deciding what goes in the TACAS optional appendix, the paper body, the data availability statement and the artifact, given that page limits exclude the bibliography and the call allows an optional appendix. Does not state an appendix length, which the call does not give.
---

# TACAS supplementary material

## What the call allows

Regular research, case-study and regular tool papers have a limit of 18 pages "(+ optional appendix)". Tool demonstration papers have 6 pages "(+ optional appendix)". Page limits exclude the bibliography. The call text read gives no page limit for the appendix and does not say whether reviewers must read it. Read on 2026-12-14 from https://www.etaps.org/2027/cfp.

So the body must stand on its own. Treat the appendix as material a careful reviewer may check, and do not rely on it for a central claim.

## Where each piece goes

| Piece | Home |
|---|---|
| Main theorem statement and proof idea | Body |
| Full proofs | Appendix, or the artifact if they are machine-checked |
| Encoding details, long definitions | Appendix |
| Extra benchmark tables, per-instance results | Appendix, with the raw logs in the artifact |
| Source code and scripts | The artifact |
| Machine-checkable proofs | The artifact, listed in the data availability statement |
| Case-study models | The artifact, with a short description in the body |

## What an artifact is

The AE page defines an artifact as any additional material (software, data sets, machine-checkable proofs, etc.) that substantiates claims in the paper and ideally renders them fully replicable. For research and case-study papers the artifact is optional and reviewed after acceptance.

## Rules of thumb

- Each appendix section opens with a pointer from the body that says what it supports.
- Number appendix items so the body can cite them.
- Do not hide a limitation in the appendix.
- If a result exists only in the artifact, say so in the body.

## Double-blind papers

For regular research papers, links in the appendix and the data availability statement must not identify the authors at submission. Use an anonymous mirror, or describe the artifact and give the link at the final version. For tool, case-study and demonstration papers, the double-blind rule does not apply.

## Output

```text
[Body self-contained for the central claims] yes/no
[Appendix pointers from the body] yes/no [Appendix length] <pages>
[Raw logs and proofs in the artifact] yes/no
[Links anonymous for a research paper] yes/no/n.a.
```

## Reverify each cycle

- The appendix wording in the call and any statement of reviewer duty to read it.
