---
title: "Does Stricter Identity Proofing Always Mean Better Security?"
socialTitle: "Security, identity proofing, and user friction"
description: "Identity proofing improves assurance, but more steps do not automatically mean better design. Security and user friction need to be evaluated together."
publishedAt: 2026-12-07
category: "World Frictions"
tags:
  - "World Frictions"
  - "Identity"
  - "Security"
  - "UX"
author: "Tsuyoshi Hadano"
draft: false
featured: false
sourceUrl: "https://csrc.nist.gov/pubs/sp/800/63/A/4/final"
cta: editorial
audiences:
  - "general"
section: "world-frictions"
industry: "other"
series: "world-frictions"
contentType: "opinion"
---

Identity assurance matters, but security should not be confused with procedural complexity. The burden on users and support teams is part of the design.

## Friction often sits on the other side of convenience

Debates about identity proofing and authentication are easy to reduce to speed, convenience, safety, or efficiency. The structural tension here is that security procedures can shift operational burden to users and support teams. A system does not need malicious intent to create a lopsided burden. If one group absorbs the extra checking, correction, explanation, or exception handling, the cost has merely moved.

## The real question is where the work goes

New functions and automated steps are visible. Small compensating tasks are not. Re-entry, verification, escalation, explanation, monitoring, and manual correction often disappear from headline metrics.

When assurance requirements increase, is there a usable recovery path for people who cannot complete the standard flow? That question separates technical capability from operational experience. A system can be valid in principle and still create avoidable friction in practice.

## Primary sources are better used as design constraints

This reserve is deliberately evergreen. It relies on primary or research material that can remain useful beyond a single news cycle. The sources address risk, user experience, transparency, accessibility, oversight, or accountability from different angles.

They should not be read as a binary instruction to adopt or reject a technology. A more useful interpretation is to treat them as design constraints: where should human judgment remain, what needs to be explained, who may be excluded, and what happens when the standard path fails?

## Do not design only for the average case

Most systems look smooth when the user has the expected device, documentation, ability, language, timing, and context. Friction becomes visible at the edges: interrupted processes, accessibility needs, unusual circumstances, missing credentials, or cases that require explanation.

If edge cases are dismissed as rare, they often reappear as concentrated support work. The system may look efficient while people outside the system perform the hidden reconciliation.

## Automation changes work more often than it removes work

Automation can reduce repetitive tasks, but it can also relocate them. Verification, exception handling, monitoring, appeals, corrections, and reassurance may still require people.

That is why an implementation plan should define not only what will be automated, but also who owns the failure path. Without that decision, responsibility can return to a person after the relevant context has been hidden inside the system.

## Four practical checks

First, can the user understand the next action? Second, is there an escape route for exceptions? Third, can a consequential decision be explained at the right level? Fourth, can a person correct the system when it is wrong?

Track retries, abandonment, support contacts, and recovery options alongside authentication success. Small, observable changes are easier to evaluate than a broad transformation whose hidden costs appear only after launch.

## Measure the work that metrics miss

Throughput, time, and cost matter, but they do not fully capture repeated questions, manual reconciliation, abandoned steps, or handoff failures. Those signals are operational evidence too.

A process can improve on a dashboard while creating more invisible work elsewhere. Good evaluation therefore combines quantitative performance with observations of where people stop, return, escalate, or compensate.

## Look at the structure, not only the tool

Security and customer experience should be treated as parts of the same risk design problem. Designers, operators, users, and frontline staff can each experience a different version of the same system.

The point of identifying friction is not to blame a particular actor. It is to compare the stated purpose of a system with the burden it actually distributes. If the purpose is sound but the burden is misplaced, the design can still be improved.

## Closing question

Convenience is not just speed or feature count. It also includes understandability, reversibility, access to a human path, and the ability to understand or contest important outcomes.

When a system becomes more convenient, whose work disappeared and whose work increased? Who now carries the exceptions? Asking those questions turns a vague discomfort into a practical design problem.

## Sources and references

- NIST SP 800-63A-4 Identity Proofing and Enrollment
  https://csrc.nist.gov/pubs/sp/800/63/A/4/final
- NIST SP 800-63-4 Digital Identity Guidelines
  https://csrc.nist.gov/pubs/sp/800/63/4/final
- NIST Digital Identity Guidelines Revision 4
  https://pages.nist.gov/800-63-4/
