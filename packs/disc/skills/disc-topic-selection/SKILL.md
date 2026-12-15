---
name: disc-topic-selection
description: Use when deciding whether a result fits DISC, the International Symposium on Distributed Computing, and whether it should go in as a regular paper or a brief announcement. Based on the 2026 call. Does not judge whether the result is correct or new.
---

# DISC topic selection

## What DISC is for

The 2026 call describes DISC as "an international forum on the theory, design, analysis, implementation and application of distributed systems and networks". It is organized in cooperation with EATCS and was established in 1985 as the biannual Workshop on Distributed Algorithms on Graphs. The 2026 symposium is the 40th, in Rome, 9 to 13 November 2026. Submissions are sought "in all areas of distributed algorithms and distributed systems", including theory, design, implementation, modelling, analysis and application. Read on 2026-12-15 from https://www.disc-conference.org/wp/disc2026/call-for-papers/. The live call for the next edition wins.

## Topics the call lists

Nature-inspired distributed algorithms; blockchain protocols; concurrent and distributed data structures, replication and consistency; distributed graph algorithms; distributed machine learning and data science; distributed operating systems, middleware and database systems; experimental evaluation of distributed algorithms and systems; fault tolerance, reliability and availability; formal methods (verification, synthesis, testing); game-theoretic and knowledge-based approaches; high-performance, cloud and grid computing; Internet and Web applications, social networks; mobile agents, swarm robotics; multiprocessor and multi-core algorithms; population protocols and chemical reaction networks; quantum distributed algorithms; security and cryptographic protocols; self-stabilizing and self-organizing systems; synchronization and transactional memory; wireless, mobile, sensor and ad-hoc networks. The list is "not limited to" these.

## Which type of submission

| Your result | Type |
|---|---|
| Original research with complete proofs or experiments, not published elsewhere | Regular paper |
| Work in progress or work presented elsewhere | Brief announcement |
| A short, elegant result that needs no longer paper | Brief announcement |
| A software distribution or a concisely describable experimental result | Brief announcement |

A brief announcement title must start with "Brief Announcement: ". A paper not accepted as a regular paper may be invited as a brief announcement.

## Decision rules

- The call says submissions "outside of the scope of the conference will be rejected without consideration", so state the distributed-computing angle in the first paragraph.
- A regular paper may not be published elsewhere or concurrently submitted to other journals or conferences with proceedings.
- Write for both audiences: the call asks for a paper accessible "to a broad audience" with "sufficient details for experts".
- If the contribution is a system with no analytical or algorithmic content, say which listed topic it serves, for example experimental evaluation or middleware.

## Output

```text
[Fit] <which listed topic> [Type] regular / brief announcement
[Original and not under review elsewhere] yes/no [Distributed-computing angle stated] yes/no
```

## Reverify each cycle

- The scope list, the two submission types and the proceedings series on the next call.
