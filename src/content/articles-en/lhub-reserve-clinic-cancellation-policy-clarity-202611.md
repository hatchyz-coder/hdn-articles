---
title: "キャンセル受付の設計: A Practical Clinic Workflow"
description: "A cancellation is complete when the slot leaves the ledger, not when a message is sent: five states from request to release, fee checks, and proof of release."
publishedAt: 2026-11-13
updatedAt: 2026-11-13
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
Tapping send frees nothing. A cancellation ends only when its slot drops out of the appointment ledger — and in elective care those instants rarely coincide. The patient's phone flips to "sent" in seconds; the ledger line moves later, after matching, fee checks, and release. Handling cancellations arriving through LHub or LINE means keeping tap and ledger strike visibly apart, because patients reasonably treat the first as proof of the second.

## The Send Button Does Not Clear the Ledger

Picture the train scene every desk knows. Tomorrow's plan collapses, a thumb finds the cancellation box, the screen answers "sent." Matter closed, thinks the patient, already replanning the freed morning. Then a reminder lands: tomorrow, please arrive early. The slot never left the ledger. Embarrassment arrives first, confusion a beat behind — wasn't this handled?

Nobody there was careless. One verb was carrying two ledger events. "Sent" means a text left a phone; "released" means a line left a ledger. A receipt proves arrival, and arrival frees nothing: the patient's calendar app still holds the entry, the clinic ledger still holds the line, only the inbox changed. Desk handling therefore refuses to let receipt language borrow release language. Until the strike happens, honest wording says a request arrived and matching has begun — nothing stronger, because wording that outruns the ledger collects its debt later as a phone call.

## Five States Between Request and Release

A sturdy release routine names five states and refuses to blur them. One: the request arrived in the inbox. Two: it is pinned to one exact booking line. Three: the fee terms tied to that line are checked — money back, or charge standing. Four: the line is struck, the slot stands open. Five: a release proof goes out, naming the freed slot. Wording follows state, never the reverse. Before pinning finishes, no slot has been touched; before the terms check finishes, no fee outcome exists to quote. Only state four gives state five anything true to say. Folding all five into one cheerful "cancelled" hides every unfinished step, and hidden steps resurface as anxious phone calls.

Named states also give the back office a queue board worth trusting. Each open request carries its current state, the evidence placing it there, and the next move with a named owner. A request parked in matching since yesterday is no scandal; it is a visible queue item awaiting one distinguishing detail. Silence about position is what corrodes trust. A short wait with a label attached is tolerable; discovering afterward that the wait had no label is not. A state name turns waiting from fog into a location, reportable in one short text: "matched, terms check running, release proof to follow."

## Matching: Which Appointment Leaves the Ledger?

Matching is the narrow gate everything else squeezes through. Three items feed the desk call: the booking line itself, the terms version attached at booking, and the payment position against that line. A surname alone can pin the wrong person. A date alone can pin a moved booking while the original line survives untouched. So the routine asks only for identifiers needed to pin one line beyond doubt — booking time, treatment name, the contact detail used at booking — then restricts who can open that record afterward.

When one request fits two candidate lines, the routine stops and asks for the single detail that splits them apart; the ledger stays untouched meanwhile. Releasing a wrong slot manufactures two problems — one patient wrongly freed, another wrongly held — where a pause manufactures one brief exchange. Moved bookings deserve special suspicion: rescheduling leaves a ghost line behind, and ghost lines attract pins meant for their replacements. Where LHub or LINE features appear to help with pinning, the desk checks the vendor's spec sheet before leaning on them. A feature assumed is a gate left open.

## Fees Are Confirmed After the Match, Not Before

Fee talk belongs downstream of the pin: a charge or refund hangs on which line is involved, which terms version governs it, and what money changed hands. Quoting a figure or waving a charge away before those checks finish borrows calm from tomorrow and repays it with a correction. The irony is a desk classic — the fast, soothing answer triggers a second exchange at higher anxiety. A steadier holding text covers three points and stops: request arrived, pinning plus terms checking under way, fee outcome to arrive through a named route. One extra sentence now; one dispute avoided later.

Terms versioning lives inside this state. The wording governing a cancellation is the wording shown at booking; editing a web page next month does not rewrite bookings already in the ledger. The routine stores which terms text accompanied each booking and tests fee outcomes against that stored text, never against the newest version. When terms change, retirement runs everywhere at once — pages, staff notes, saved snippets lose the old wording together — or two fee schedules get quoted for one slot. Fee accuracy starts as version accuracy; arithmetic comes last.

## What a Confirmation Must Prove

A release proof has one job: prove the slot left the ledger. Receipts prove arrival, settled back in state one. A proof worth sending names the freed appointment — date, time, treatment — states plainly that the line has been struck, then handles money honestly: the fee outcome if the terms check has closed, or the next step if it has not. "Arrived," "being matched," and "released" mark three ledger positions, and exact labels tell patients whether their own calendars are free. A proof omitting which appointment was freed resembles a till receipt with a total but no items: polite, formal, impossible to check. Before sending, staff read the struck line back from the ledger screen to confirm the strike, rather than trusting an earlier tap — catching the classic failure where release was clicked, silently failed, and proof sent anyway. Confirm the ledger, then send the text.

## Two Hands: The Appointment Ledger and the Billing Ledger

Two owners read the same cancellation through different ledgers, and trouble starts when either announces the other's finish line. The appointment hand owns pinning and release; the billing hand owns payments, refunds, and fee application. Handovers carry four things in writing: what the patient asked for, where pinning stands, which fee points remain open, and what next contact was promised. Written, not remembered — a day off must never freeze a half-released slot. If a patient's text veers clinical — symptoms, whether care is still needed — the desk script halts and a clinician takes the thread; striking a line settles a calendar entry, nothing about health. Tools may carry records between hands only inside what each tool actually does and who may open it; anything else keeps a human routine behind it.

Each hand also guards against answering the patient's whole ask from whichever ledger sits closest. The appointment hand, slot freshly struck, feels pulled to estimate the refund; the billing hand, refund settled, feels pulled to declare the cancellation finished. Both pulls feel helpful; both breed corrections. Before any text leaves, its sender checks which ledger the wording speaks for, and whether the other ledger needs its own sentence — or its own owner.

## Correcting the Record When a Slot Survives

Sooner or later a patient finds a slot that survived its cancellation request. The repair path needs settling before that morning: who digs into the surviving line, which route carries the correction, and what final proof closes the matter. The correction text splits in two — what now stands settled, stated firmly, and what remains open, stated without varnish — and travels from one desk voice only. Two desks issuing two versions turns a repair into a second incident.

Afterward, the team reads the wreckage for design clues rather than culprits: where requests stalled, which holding-text sentence invited the misreading, whether retired terms wording still lingers on a page or snippet. Each answer tightens the routine at the joint that bent. Success was never a fast inbox. Success is a shared fact landing at the same moment on both sides of the screen: the slot is gone from the ledger, the proof names it, and the patient's calendar and the clinic's ledger finally agree.
