# MSWiM skills

CORE 2026 rank: `A`. This is a label from the [ICORE 2026 list](https://portal.core.edu.au/conf-ranks/), not a submission rule. The folder stays here if a later edition changes the rank. Browse [by rank](../by-rank/).

## What is different about MSWiM

MSWiM is the International Conference on Modeling, Analysis and Simulation of Wireless and Mobile Systems; the 28th edition is on 26 to 30 October 2026 in Paris. These skills follow the EasyChair call because the official site, mswimconf.com, could not be read: its TLS certificate had expired and the check was not bypassed. The call is short. It wants original full papers presenting new research with an emphasis on rigorous performance evaluation, and short papers for early ideas, reviewed by technical program committee members and other experts, and it requires work that is unpublished and not under review elsewhere. It gives no template, page limit, anonymity rule, rebuttal, artifact, camera-ready, talk or poster rule, and it prints conflicting June 2026 registration and submission dates plus a stale sentence about a 2025 edition, so every skill points back to the official site.

Call: https://easychair.org/cfp/MSWIM-2026

Stored length: Call gives no page limit or template. Printed 2026 dates: abstract registration and submission 1 June 2026 in the header; paper registration 14 June 2026 (extended) and submission 1 June 2026 in the text; conference 26 to 30 October 2026, Paris. Read on 2026-12-15 from the EasyChair call.

| Skill | What it does |
|---|---|
| [mswim-topic-selection](skills/mswim-topic-selection/) | Use when deciding whether work fits MSWiM: modeling, analysis and simulation of wireless and mobile systems with an emphasis on rigorous performance evaluation, the call's topic list, and full versus short papers. Reports fit. Does not rank ideas. |
| [mswim-workflow](skills/mswim-workflow/) | Use when planning an MSWiM submission: the EasyChair call gives conflicting June deadlines for registration and paper, an October conference week in Paris and no notification or camera-ready dates, so the plan starts from the live call. Does not set this year's dates. |
| [mswim-writing-style](skills/mswim-writing-style/) | Use when drafting an MSWiM paper: the call asks for high-quality original work emphasizing rigorous performance evaluation, with full papers presenting new research and short papers for early ideas, and states no template or style rule. Does not write the text. |
| [mswim-related-work](skills/mswim-related-work/) | Use when positioning an MSWiM paper: placing the model or protocol against prior analytical, simulation and measurement work, and the rule that papers must be unpublished and not under review elsewhere. Does not choose citations. |
| [mswim-experiments](skills/mswim-experiments/) | Use when designing and reporting MSWiM evaluations: the call stresses rigorous performance evaluation, simulation and measurement tools and testbeds but sets no protocol. Lists what to report for models, simulations and measurements. Does not run experiments. |
| [mswim-reproducibility](skills/mswim-reproducibility/) | Use when making an MSWiM evaluation repeatable: the call describes no reproducibility, artifact or data policy, so this skill lists what to record for simulations and measurements and tells you where to look for a policy. Does not invent a rule. |
| [mswim-supplementary](skills/mswim-supplementary/) | Use when deciding what accompanies an MSWiM paper: the call states no supplementary material, appendix or page-limit rule, so this skill says to confirm on the official site and gives a safe default of a self-contained paper. Does not invent limits. |
| [mswim-artifact](skills/mswim-artifact/) | Use when asked about artifacts at MSWiM: the EasyChair call describes no artifact evaluation or badges, only topics on tools, prototypes and testbeds. Says what is and is not stated. Does not invent a process. |
| [mswim-submission](skills/mswim-submission/) | Use when auditing the final MSWiM PDF: the call states only that papers are unpublished and submitted through the conference website, with no template, page limit or anonymity rule, so this sweep checks hygiene and tells you to confirm the rules on the official site. Reports blockers. Does not edit. |
| [mswim-review-process](skills/mswim-review-process/) | Use when anticipating MSWiM reviews: papers are reviewed by technical program committee members and other active experts for quality and relevance, in a highly selective venue, with no review form, scale, anonymity rule or rebuttal stated. Does not predict scores. |
| [mswim-author-response](skills/mswim-author-response/) | Use when asked about an author response at MSWiM: the EasyChair call describes none. Says what is and is not stated and what to do after notification. Does not invent a rebuttal. |
| [mswim-camera-ready](skills/mswim-camera-ready/) | Use when preparing an accepted MSWiM paper: the EasyChair call gives no camera-ready date, template, page limit, copyright or presenter rule, so this skill lists what to confirm and gives a hygiene sweep. Reports blockers. Does not edit. |
| [mswim-oral](skills/mswim-oral/) | Use when preparing an MSWiM talk: the call states no talk length, format or remote policy, only the conference week in Paris. Says what is and is not stated and gives a plan. Does not set the slot. |
| [mswim-poster](skills/mswim-poster/) | Use when asked about a poster at MSWiM: the EasyChair call describes no poster track or format, only full papers and short papers in the technical program. Says what is and is not stated. Does not invent a poster process. |

```bash
mkdir -p ~/.claude/skills ~/.agents/skills ~/.gemini/config/skills
cp -R packs/mswim/skills/* ~/.claude/skills/
cp -R packs/mswim/skills/* ~/.agents/skills/
cp -R packs/mswim/skills/* ~/.gemini/config/skills/
```
