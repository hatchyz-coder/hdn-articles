---
title: "Does Stricter Identity Proofing Always Mean Better Security?"
socialTitle: "Security, identity proofing, and user friction"
description: "Adding steps to identity proofing does not automatically add security. NIST SP 800-63 Rev. 4 shows how assurance levels and recovery paths decide who is protected or burdened."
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

"Stricter identity proofing means better security" is only half true. Strengthening how evidence is checked does raise resistance to impersonation. But strictness that merely adds steps can raise user burden without raising security at all. NIST's digital identity guidelines, SP 800-63 Revision 4, reframe the question. What matters is not how strict a process feels, but which attacks it is designed to withstand — and what happens to the legitimate user who fails it. When friction increases, who does it actually land on? Before it stops an impersonator, it may already be weighing most heavily on the legitimate user. That destination of the burden is the thread this piece follows.

## Identity Proofing Is Three Checks, Not a Pile of Documents

SP 800-63A-4 defines identity proofing as the process of establishing a relationship between a subject accessing online services and a real-life person, to some degree of assurance. The process has three steps: identity resolution, determining that the claimed identity corresponds to a single, unique, real individual; evidence and attribute validation, confirming that the supplied evidence is genuine, authentic, and accurate; and identity verification, confirming that the applicant is the genuine owner of the presented evidence. Fraud mitigation — detecting and preventing access with a fraudulent identity — is an expected outcome alongside them.

This structure carries an uncomfortable implication for security theater. The strength of identity proofing is decided by how well resolution, validation, and verification are each performed, not by how many documents were collected. A step that strengthens none of the three adds friction, not security. Adding gates and calling the result safety is the most expensive misunderstanding in authentication design: it spends user patience and buys nothing.

It is not unusual for someone who has just moved, and does not yet have proof of the new address in order, to work through identity proofing on a phone between other tasks and be rejected again and again at the document-photo step. They are exactly who they claim to be; they simply cannot satisfy the document conditions and the photography conditions at the same time. An impersonator arriving with stolen evidence, by contrast, can prepare the angle and the lighting in advance. Friction designed to stop fraud can therefore stop the legitimate user with complicated circumstances first.

## IAL1 to IAL3: Every Level Names the Attacks It Is Built to Stop

SP 800-63A-4 defines three identity assurance levels, and each is described by the threats it addresses. IAL1 supports the real-world existence of the claimed identity and is designed to limit highly scalable attacks such as automated enrollment attacks, synthetic identities, and attacks using compromised personal information. IAL2 requires additional evidence and more rigorous validation and verification, adding protection against scaled and targeted attacks, basic evidence falsification, evidence theft, and social engineering. IAL3 adds a trained proofing agent in an on-site attended session and at least one biometric characteristic, aiming at more sophisticated attacks, advanced evidence falsification, and repudiation.

The lesson is that "stricter" is not an abstract dial. Raising an assurance level means buying resistance to a named class of attacks. When an organization demands the highest level without naming the threat, the user burden is guaranteed to grow while the security gain remains unexplainable. Strictness nobody can explain is not a security control. It is a ritual with a login screen.

## Demanding the Maximum Everywhere Turns Security into User Burden

The base volume, SP 800-63-4, explicitly promotes a risk-based approach rather than a compliance-oriented one. Digital identity risks are dynamic and exist along a continuum, and no assurance level can comprehensively address every risk an organization will face. The guidelines even suggest partitioning a service so that less sensitive functions can be available at a lower level of assurance, improving access without compromising security.

In other words, applying maximum identity proofing to everything is not the safe default it appears to be. Opening an account or authorizing a high-risk action warrants high assurance. Applying the same rigor to low-risk browsing mostly manufactures abandonment. The guidelines also insist that digital identity risks extend beyond the service provider to individuals and communities, and that privacy and customer experience should be considered alongside security. A user who cannot get through the process is not an externality of the security design. In NIST's framing, that user is one of the risks the design must manage.

## The Way Back for People Who Fail Is Part of the Security Design

When assurance requirements increase, is there a usable recovery path for people who cannot complete the standard flow? SP 800-63A-4 treats this as a design requirement, not an afterthought. Credential service providers should offer options for applicants with different means, capabilities, and technologies: multiple types and combinations of identity evidence, multiple validation sources, multiple verification methods, and exception handling such as trusted referees and applicant references for people the standard path cannot serve.

User burden also begins before the proofing session starts. The usability guidance stresses preparation: telling users in advance what evidence will be required, how long the process is expected to take, and where to get help. Confirmation codes should come with advance notice of when they will arrive and how long they remain valid. A user who fails because nobody explained which documents to bring has not been stopped by security; they have been stopped by missing instructions. The customer-experience chapter states the goal plainly: minimize user burden and enrollment friction, make it easy to do the right thing and easy to recover when the wrong thing happens. Providers are required to assess customer-experience risks and reassess them periodically. An identity system that measures authentication success but never measures abandonment, retries, or support contacts is, by this standard, unfinished. An "exception" that happens every day is not an exception. It is the specification.

## What Revision 4 Actually Tightened: Evaluation, Not Just Procedures

Revision 4, released in July 2025 after an almost four-year process and nearly 6,000 public comments, is the first major revision since 2017. Its changes include expanded fraud requirements for identity proofing, controls for injection attacks and forged media such as deep fakes, integration of syncable authenticators like synced passkeys, and recommended continuous evaluation metrics. Read closely, the direction of travel is not simply "more steps." New attack techniques get new countermeasures, while the guidelines simultaneously emphasize considerations for improved customer experience.

SP 800-63A-4 also expects identity proofing services to incorporate privacy-enhancing principles such as data minimization and good usability practices that minimize applicant burden while still accomplishing the expected outcomes. Collecting ever more personal information in the name of security enlarges both the breach impact and the user burden. Stricter identity proofing improves security only when validation and verification genuinely strengthen against a defined threat. Tracking retries, abandonment, support contacts, and recovery options alongside authentication success is how security and user experience end up on the same design table — which is where NIST insists they belong.

The answer to the title's question turns on where the burden lands. If the friction meant to prevent fraud weighs more heavily on legitimate users than on impersonators, the tightening has not raised security; it has simply sent security's bill to the wrong people. Whether stricter proofing is safer should be measured not by the number of steps, but by who is stopped and who gets through.

## Sources: The NIST SP 800-63 Revision 4 Suite

The discussion of identity proofing, authentication assurance, security, and user burden above is based on the following primary sources.

- NIST SP 800-63A-4 Identity Proofing and Enrollment
  https://csrc.nist.gov/pubs/sp/800/63/A/4/final
- NIST SP 800-63-4 Digital Identity Guidelines
  https://csrc.nist.gov/pubs/sp/800/63/4/final
- NIST Digital Identity Guidelines Revision 4
  https://pages.nist.gov/800-63-4/
