---
title: "予約変更時の引き継ぎ: A Practical Clinic Workflow"
description: "In reschedule handoffs, the easiest thing to lose is the fact that nothing is confirmed yet. Design the relay so an unfinished change is handed over unfinished."
publishedAt: 2026-11-08
updatedAt: 2026-11-08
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
A reschedule looks like a simple swap of dates. Underneath, it is a relay race. The patient hands over a request; the desk checks availability; someone confirms; someone records. Each runner carries not a finished answer but a state — received, checking, awaiting reply, confirmed — and the race is lost whenever a state is passed on as though it were a conclusion. To design a reschedule handoff is to decide how half-finished work moves — labelled truthfully — from one pair of hands to another.

## The baton is a state, not an answer

Picture a patient who writes on Friday evening asking to move Tuesday's appointment to Thursday. The message is read, a reply goes out saying the clinic will check, and the weekend begins. On Monday, a different staff member opens the thread, sees the exchange, and assumes Thursday was settled. The patient, meanwhile, has rearranged work around Thursday. Nobody lied. The baton simply changed meaning mid-pass: "we will check" was received as "it is done."

That mutation is the reschedule handoff's characteristic failure, and it rarely comes from carelessness. Its root is a filing habit: storing what was said rather than what stage things have reached. A thread shows what was said; it does not declare what is currently true. The relay design therefore begins with a discipline: every open change carries an explicit state, and the state — not the latest message — is what the next runner receives.

## Labels that tell the truth about unfinished work

States need names that refuse to flatter. "Received" should signify nothing beyond this: a request exists; no action has yet been taken. The label "checking availability" ought to signify that one identifiable person is examining the diary right now. "Awaiting patient reply" means the ball is visibly in the patient's court, with the question that was asked attached. "Confirmed" is reserved for the moment the new slot is actually held and the patient has been told so. A vocabulary this plain feels pedantic until the first Monday morning it saves.

Every stage, moreover, needs both a named owner and an expiry expectation. "Checking availability" without an owner is a hope, not a state. And a state ages: availability checked on Friday describes a calendar that may no longer exist on Monday. The relay record should therefore say not only what the state is, but when it was set and how long it may be trusted. Staleness, made visible, is what keeps a relay honest across weekends and holidays.

Weekends deserve a special mention, because relays so often rest there. A change requested on Friday evening sits in its state while slots move on Saturday's bookings. Monday's desk inherits a state that describes a world two days gone. The freshness expectation handles this if it is honest: Friday's "checking availability" should wake up on Monday as "re-check first," not as a fact. Designing the relay for its longest rest — the holiday stretch — is what separates a handoff system from a handoff hope. The baton does not care what day it is; the record must.

## Passing the negative: what has not happened yet

The most valuable part of a handoff is often the negative information: what has not been done. The patient has not yet been told the new time. The old slot has not yet been released. The physician's schedule has not yet been adjusted. Runners naturally report progress; relay design must make them report the remaining distance with equal care. A handoff note that reads "Thursday requested, availability unchecked, patient not yet informed" is worth more than a cheerful "handling it," because it tells the next runner exactly where the race stands.

This is also where LHub and LINE earn their keep — and where their limits must be respected. Threads do preserve the patient's phrasing and the clinic's responses, and that preservation has real value. Yet a message thread is powerless to declare what stage a change has reached. That declaration belongs to the clinic's own ledger, kept by human hands, and the design may lean only on features the vendor's published specifications and the contract truly guarantee. Treating the thread as the record is how "we will check" mutates into "it is done."

## Who may say "confirmed"

A relay also needs an agreed answer to a deceptively simple question: who may declare a change confirmed? If anyone who touches the case may speak the word "confirmed," the labels dissolve into opinion. Restricting that declaration to the person who performed the availability check — or to a named deputy acting on their record — keeps the vocabulary honest. Everyone else may describe states; only the checker may close them. That single restriction prevents more false confirmations than any amount of careful wording, because it ties the strongest word in the system to the one pair of eyes that earned it.

Identical discipline applies to the leg the patient runs. When the clinic proposes a new slot, the proposal is a state, not a settlement, until the patient accepts it. Records that jump from "proposed" to "confirmed" on the clinic's enthusiasm alone manufacture the classic failure: the patient arrives at the old time, or at neither. The relay is only complete when both runners — clinic and patient — are holding the same state.

## The patient's side of the relay

Patients run their own leg of this race, and the relay design should make their leg easy to run well. A proposal message that offers one new slot with a clear way to accept or decline — and a deadline after which the offer expires — lets the patient complete their pass in seconds. A proposal that asks an open-ended "when would suit you?" hands them the whole calendar to solve. The difference shows up in reply speed: bounded choices get answered; open questions get postponed, and postponed answers are where freshness goes to die.

The patient's silence also needs a designed meaning. If no reply arrives by the stated deadline, the state should move — visibly — to "proposal expired, original slot unchanged," and the patient should be told so in one short message. Silence interpreted by assumption is the relay's oldest trap: the clinic assumes acceptance, the patient assumes the original booking stands, and both are sincere. A relay that assigns silence an explicit state, and announces it, removes that trap entirely.

## When a change changes again

Some changes change twice. The patient who moved Tuesday to Thursday writes again on Wednesday: Thursday no longer works either. A relay designed only for single passes handles this badly, layering a second negotiation over the first one's remains. The record must therefore treat each new request as a fresh leg with its own state, while preserving the history that explains how the appointment arrived at its current shape. The old slot's release, in particular, should wait until the newest state is confirmed; releasing early to tidy the calendar can leave the patient with no appointment at all.

Double changes also test the freshness rule hardest. Availability checked for the first move is stale for the second. The honest relay says so, out loud, in the record: "re-checking; previous check superseded." Patients forgive a second wait far more readily than they forgive discovering that the clinic acted on a calendar that no longer existed.

## The handoff note: five lines that carry the race

A workable handoff note is short enough to write under pressure and complete enough to run on. Five lines suffice: the patient's request in their own terms; the current state label; what has explicitly not happened yet; the owner of the next action; and the freshness expectation — when this state expires and must be re-checked. Anything longer will be skipped on busy days; anything shorter loses the negative information that makes the pass safe.

Shift changes are where this note proves itself. The evening desk does not need the day's whole story; it needs to know which races are still running, who holds each baton, and which states will be stale by morning. A relay board reviewed at handover — even a simple list, read aloud — converts private knowledge into shared state. By nightfall, no patient's pending change should be living solely inside a single memory.

## Reviewing the relay, not the runners

When a reschedule goes wrong, the review should examine the passes, not hunt for a culprit. Count the cases where a state was read as a conclusion, where freshness expired unnoticed, where "confirmed" was spoken by someone who had not checked. Those counts point at the relay design — its labels, its ownership rules, its expiry habits — and design can be repaired without blame. A clinic that reviews its relay this way will find the same few failure shapes recurring, and each repair makes the next pass cleaner.

Only when clinic and patient are looking at an identical stage, the earlier slot's fate has been settled, and the ledger states all of it in language a newcomer could act on, is a reschedule truly complete. Until then, the honest thing to pass is not an answer but a labelled, owned, time-stamped state. That is the whole craft of the handoff: the baton travels, and its meaning travels with it.
