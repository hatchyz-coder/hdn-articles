---
title: "Using LHub to Connect LINE Reservations, Questionnaires, Payments, and Follow-up"
description: "A practical guide for clinics designing a connected LINE patient journey with LHub across reservations, questionnaires, payments, and follow-up."
publishedAt: 2026-07-16
category: "LHub"
tags:
  - "LHub"
  - "LINE"
  - "Clinic Operations"
  - "Reservations"
  - "Questionnaires"
  - "Payments"
author: "Tsuyoshi Hadano"
draft: false
sourceUrl: "https://hdnjapan.com/lhub.html"
cta: consultation
audiences:
  - "clinic"
  - "lhub"
section: "lhub-usecase"
industry: "medical"
series: "lhub-use-cases"
contentType: "practical-guide"
---

## Where does a booking go when the payment screen closes?

Picture a patient on the evening train, phone in hand, inside your clinic's LINE account. She picks a date and time from the reservation calendar and answers every questionnaire item. Then the payment screen asks for her card details just as her station arrives, and she closes the phone. In her mind the booking is nearly done and she will finish it later. On the clinic's side, she is simply a reservation that never completed. Unless staff can see who stopped, and at which step, there is no one to follow up with.

Here is the discovery worth naming. Dropping out of a reservation or payment flow does not always mean the patient lost interest. Often, ordinary life simply interrupted a long procedure. The loss happens afterwards, when the clinic treats someone who stopped halfway exactly like someone who never started. Connecting reservations, questionnaires, and payments on LINE with LHub turns that invisible halfway point into something the team can actually act on.

## Drop-off gathers at three points in the flow

The first point is the questionnaire. If every question the clinic would like to ask appears before the booking is confirmed, patients postpone the whole thing. Splitting items into what is needed before the reservation and what can wait until the visit removes a common reason to stall on a phone screen.

The second point is the jump to payment. The calendar step felt smooth, but paying means moving to another screen, choosing a method again, and checking the amount again. Each extra step widens the window for a train door, a child, or a phone call to interrupt. Payment guidance for self-pay care belongs inside the same LINE flow as the reservation, presented as its continuation rather than a separate errand.

The third point is silence about what happens next. Will paying confirm the booking? What should the patient bring? Until when can they cancel? Hesitating before paying money into an unclear process is reasonable. A short note beside the payment step, explaining what follows once payment completes, shrinks that hesitation.

## Making the halfway state visible with LHub

LHub connects reservations, questionnaires, payments, customer records, and messaging on top of a LINE Official Account. For drop-off, the valuable part is not spectacle but visibility. Tags and labels let the whole team share states such as questionnaire complete and payment pending, or reservation confirmed, so follow-up no longer depends on one staff member's memory.

In practice, the clinic designs automated responses and completion messages around real events: a form submitted, a payment finished, a reservation confirmed. Someone whose payment is unfinished receives a note that says so, plus the single step needed to resume. Rich menu switching can then show the resume entry first to people waiting on payment, while confirmed patients see visit-day guidance instead. Because the menu changes with the patient's state, nobody has to work out where they left off.

## The follow-up message: short, and paired with what happens after

A message to a patient waiting on payment should read as a way back in, not as pressure. It needs three things only: where the process stopped, what to do next, and what arrives once it is done. Wording along the lines of your booking is paused just before payment, please continue from this link, and visit details will follow once payment is complete covers all three. Discounts and urgency have no place here; self-pay care runs on trust.

Decide in advance who receives which message. A person who stopped mid-questionnaire needs different guidance from a person who stopped at payment. Keeping those states separate as LHub tags lets the clinic send the right note to the right group instead of one broadcast to everyone. Assigning an owner and a timing for each tag is what turns follow-up from good intentions into an operating routine.

## Count the flow in three separate numbers

Measure the funnel as three counts: reservations started, questionnaires completed, and payments completed. A single total for finished bookings cannot tell you whether people are leaving at the questions or at the payment screen, and without that you cannot choose a fix. With the three counts apart, the clinic can judge whether to trim questionnaire items, rewrite the payment guidance, or change when the follow-up message goes out.

Three checks are worth taking away today. Walk your own LINE booking flow to the very end, as a patient would. Confirm that the payment-pending state is visible to every staff member who might act on it. Then reread the message you send to people who stopped, and check it names the stopping point, the next step, and what happens after completion. Drop-off will not reach zero, but once the halfway point is visible, more of those patients will find their way back.
