---
title: "決済確認と受付の境界: A Practical Clinic Workflow"
description: "Payment is not a permit for care. The money, appointment, and clinical ledgers answer different questions; settle, authorize, and approve must never be merged into one 'complete.'"
publishedAt: 2026-11-12
updatedAt: 2026-11-12
category: "LHub Operations"
tags:
  - "LHub"
  - "Clinic Operations"
  - "Workflow"
author: "Tsuyoshi Hadano"
draft: false
featured: false
cta: "lhub"
audiences:
  - "lhub"
section: "lhub-usecase"
industry: "medical"
series: "lhub-use-cases"
contentType: "practical-guide"
---
Paying buys no permission for care. A settled charge settles a money query and stops there; whether a treatment proceeds or a prescription gets written rests with a clinician who has assessed the person in front of them. Front-desk handling around LHub or LINE channels keeps those two rulings in distinct columns, because a single glowing "complete" will merge them overnight if nobody stops it.

## A Payment Receipt Is Not Clinical Approval

Take the familiar night-before scene. Online payment for tomorrow's elective visit goes through, the screen flashes its confirmation, and the patient exhales: tomorrow is secured. Morning brings a colder sentence at the desk — a professional assessment still stands between arrival and care. Money moved; nothing clinical was ever ruled on. The sting in that exchange has little to do with the amount. It comes from the muscle inside the word "complete," which sounded like a verdict on the whole visit.

Blaming the patient's reading misses where the boundary dissolved: in the wording, hours earlier, on a screen that proved funds had moved and let that proof pose as a broader promise. A payment receipt certifies a transfer — nothing about suitability, safety, or need. Wording respecting that narrow authority ("money confirmed, assessment still ahead") costs one clause and saves the desk from retracting a promise nobody meant to make.

## Three Ledgers, Three Different Questions

The boundary sharpens once three ledgers stand side by side, each answering its own query. The money ledger tracks whether a charge settled, a refund is owed, a balance lingers. The appointment ledger tracks whether a slot is held, matched to its payment, moved, or freed. The clinical ledger tracks whether a clinician has assessed this patient and approved a course of care. Influence flows between ledgers; identity never does — a settled money line leaves the clinical ledger precisely as blank as before. The quiet irony of one "complete" banner is that it claims to speak for all three while staff still check them singly. Any status surfaced through LHub or LINE therefore names its ledger outright — payment settled, slot held, assessment pending — inside what the vendor spec sheet supports.

Speed widens the trap. Money moves in seconds; appointment matching crawls, sometimes across a full working day; clinical assessment moves slowest, frequently not until the visit. Announce the fastest ledger's finish without naming its object, and listeners hear the slow ledgers finishing too. The quicker a confirmation lands, the more precisely it must say what stands confirmed — and what does not.

## Settle, Authorize, Approve: Three Verbs, Three Owners

Verb discipline carries most of this boundary. Settle belongs to payments: funds are captured, the charge turns final inside the money ledger. Authorize, in desk usage, belongs to reception: a booking is accepted as properly matched and cleared to advance toward check-in. Approve belongs to clinicians alone: this treatment, for this patient, is judged appropriate. Sentence by sentence, the verbs stay in their lanes. "Your payment has settled" answers the money query and no other. "Your booking is authorized for check-in" answers the reception query. Neither borrows the authority packed into "approved," because borrowed authority gets spent by patients as if it were real.

Here sits the discovery worth taping above the desk: a finished payment answers the money query only, and "complete" is meaningless until its object is attached. Complete what? Recorded in which ledger? Ruled by whom? Run those three checks against every draft notification and nearly every boundary slip gets caught while still cheap. A notification surviving them can be trusted at midnight, read half-asleep; one failing them gets read in the strongest sense available — care itself was promised.

## Between Having Paid and Being Cleared for Care

Desk checks before a visit run across three records: payment status, the appointment line, and the refund terms governing that booking. A settled payment never matched to its booking finishes nothing; it funds a query and waits. A matched booking clears nobody for care; it schedules the assessment that will rule. Treating settlement as approval converts an administrative fact into a clinical promise — brutally expensive to retract across a front desk with a waiting room listening. Payment systems know cards, not the person holding one, and desk wording must never let their confidence speak in a clinician's voice. The instant a reply turns clinical — symptoms, suitability, urgency — templates stop and a clinician takes the thread.

Matching is where the money and appointment ledgers either shake hands or don't: payment record and booking line have to be shown to belong to the same patient and visit before either counts as settled fact. Finish that handshake the day before and the morning conversation stays calm — money confirmed, slot confirmed, assessment next. Leave it to the visit morning and every loose thread arrives at once, worn like a uniform of anxiety. Boundaries cost least the day before anyone tests them.

## What Billing Can Answer, and What It Must Not

Billing owns the money ledger's answers: confirming settlement, applying refund terms to a particular booking, walking through refund steps and timing. Ownership travels with a written record — payment status, matching result, next contact promised — so an absence never strands an explanation mid-sentence. What billing must never answer is whether care will happen. A warm "that should be fine" quietly pre-empts the clinical ledger; patients hear approval where only politeness was offered. Notifications through LINE keep the boundary visible by naming billing checks and professional assessment as distinct steps, each with its own outcome. A wait carrying a named reason feels shorter than a wait carrying none.

Amounts obey the same timing: figures get quoted only after terms version and payment record have been rechecked against the booking. A number offered early hardens into an entitlement within one rereading. Right figure, right ledger, after proof — never before it.

## When Refund Wording Drifts, Correct the Ledger in Public

Refund explanations drift: one notification implies money returns in full, another cites a terms condition that trims it. Drift needs a repair procedure settled in advance. One owner rechecks payment status plus the terms version tied to the booking; one channel sends a correction laying earlier and corrected wording side by side, marking which one stands. Patients holding two conflicting texts need to see the clinic choose, not hear a third version float past.

Most drift is helpfulness arriving one step ahead of proof. A figure volunteered before the terms check makes the later, accurate explanation sound like an excuse. Auto-generated wording therefore never embeds unconfirmed refund conditions, and automated sending through LHub or LINE stays inside what the tool actually does, confirmed against current vendor material. A proper correction is no apology performance; it brings money ledger, appointment ledger, and patient understanding back into agreement, visibly, from one owner.

## One Sentence That Carries the Night's Payment into the Morning

The entire boundary fits inside one sentence pattern, repeated without drift: payment settled; appointment at a named status; professional assessment at the visit will rule on care. Three clauses, three ledgers, three owners — no clause impersonating another. That pattern belongs on the payment screen, in the follow-up notification, and in the pre-visit reminder, because patients adopt the strongest reading on offer: care itself was promised. After launch, the clinic reviews where refund wording wandered and settlement got mistaken for approval, reading those cases as design evidence. Success is not tallied in settled charges; it shows up in mornings with no surprises, where "complete" always arrived carrying its object.

Consistency makes that sentence believable. Let the screen say bare "complete," the follow-up "booking confirmed," and the reminder "assessment required," and the patient receives three strengths of promise — then believes the strongest. Aligning them costs almost nothing: same object on "complete," same ledger separation, same named next step. Elective care runs on trust surviving the morning after payment, built less by reassuring words than by words that never need taking back.
