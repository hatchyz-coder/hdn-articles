---
title: "フォームは項目数より負荷を見る — Practical Workflow Design"
description: "Form abandonment rarely comes from field count; it comes from one field that cannot be answered now. Read each field's effort ledger and lighten the heaviest first."
publishedAt: 2026-10-28
updatedAt: 2026-10-28
category: "LHub Operations"
tags:
  - "LHub"
  - "LINE Operations"
  - "Workflow Design"
author: "Tsuyoshi Hadano"
draft: false
featured: false
cta: "lhub"
audiences:
  - "lhub"
section: "lhub-usecase"
industry: "other"
series: "lhub-use-cases"
contentType: "practical-guide"
---
"Judge a form by its load, not its field count" points at an observation that comes before any trimming. People who abandon a form midway were rarely overwhelmed by volume; they struck a single field they could not answer in that moment, and stopped. Load is set not by the total but by the heaviest field. In LHub and LINE form design, the first task is not counting fields but reading what kind of effort each field demands.

## Searching for a number on a moving train

Picture someone on a train, phone in one hand, filling in a booking form between stations. Name, contact, preferred date — all easy. Then: "member number," or "the exact name of your current plan," or a date that requires checking a card in a bag that is on the luggage rack. The train arrives. The form does not survive the platform. Nothing about the field count was unreasonable; one field simply demanded a search the moment could not supply.

That moment is the unit of analysis. Every field draws on one of four accounts: recall (the answer is in memory), search (the answer exists somewhere else and must be fetched), decide (the answer requires a judgment the person has not yet made), and redo (an earlier answer must be revisited because something changed). A form's true load is the sum of these withdrawals, weighted by the circumstances in which they are demanded — and the heaviest single withdrawal, not the total, is usually where abandonment happens.

## Reading the effort ledger, field by field

Auditing a form means walking its fields and entering each one's effort type in the ledger. Recall fields are cheap and can be asked early. Search fields are expensive and should be asked only when the information is genuinely needed at this stage — or deferred to a confirmation step where the person is at a desk, not on a train. Decide fields are the most expensive of all: asking someone to choose a plan, a course, or a commitment before they have the information to judge is a withdrawal against an empty account. Redo fields are pure waste and should be engineered away: any place where an earlier answer must be re-entered or contradicted is a bookkeeping error in the form itself.

The ledger also exposes a common illusion: fields that look cheap because they are short. A single dropdown with forty options is a decide field wearing a recall field's clothing. A date picker that cannot accept "undecided" forces a decision the person came to the form precisely because they had not made it. Length is visible; effort is not. The ledger makes effort visible.

## Lightening the heaviest field first

Once the ledger is read, improvement order becomes obvious: lighten the heaviest field before touching anything else. A search field can often become a recall field by accepting an approximate answer now and verifying later. A decide field can be split: ask for a preference now, confirm the commitment after the information that informs it has been delivered. A redo field can usually be deleted outright, or pre-filled from the earlier answer it duplicates.

This ordering matters because form improvement budgets are finite, and the usual instinct — shave a field here, shorten a label there — spends them on the total while the maximum stands untouched. Abandonment statistics will barely move. One field lightened from search to recall can move them more than five fields deleted. The ledger's lesson is that forms fail at their peaks, so repairs belong at the peaks.

## Error messages are load too

One more account hides in the ledger: recovery work. When a submission fails, the error message decides how much extra effort the person must spend. "Invalid input" charges full price: the person must guess which field, what format, and whether their other answers survived. A message that names the field, shows the expected shape, and preserves everything already entered charges almost nothing. Recovery load is invisible in field counts, yet it converts directly into abandonment at the final step — the cruelest place to lose someone, since they had already done all the work.

Progress indicators deserve the same ledger scrutiny. A progress bar that advances by field count lies when the heavy fields cluster at the end; a step indicator that names the stages — "about you", "your request", "confirmation" — tells the truth in the user's own terms. Honest progress converts waiting into patience, because the person filling in can see the shape of what remains. Dishonest progress does the opposite: it spends trust to buy a few seconds of calm, and the bill arrives at the heaviest field, where the remaining distance suddenly doubles. The ledger records that betrayal as abandonment, and it is right to.

One more account hides in the ledger: waiting work. Forms that pause — a slow screen change, a verification step with no progress sign, a submission that hangs without acknowledgement — charge the person filling in in uncertainty. Did it go through? Should I tap again? Waiting work rarely appears in field counts, yet it converts directly into duplicate submissions and support enquiries. Design against it: acknowledge immediately, show progress where a step genuinely takes time, and close with a screen stating plainly what was received. Uncertainty is load too, and it is the easiest kind to remove.

## The small screen is the honest screen

Forms are usually designed on large monitors and used on small phones, and the ledger changes with the screen. Search fields become heavier when the answer lives in another app. Decide fields become heavier when the comparison table cannot be seen alongside the choice. Testing the ledger on the smallest screen in actual use — one hand, bright light, a train's worth of attention — is not pessimism. It is accounting under real conditions.

Where LHub or LINE carries the form, the same accounting applies, with one addition: only capabilities confirmed in published specifications and the contract should be assumed. Pre-filling from profile data, saving drafts, resuming later — each of these lightens specific ledger entries, but only if the capability is genuinely available in the contracted setup. Designing against assumed features produces forms whose load was calculated for a system that does not exist.

## Balancing the books

A form's accounts balance when every field can justify its withdrawal: the information is needed now, the effort type matches the moment, and the heaviest field has been lightened as far as honesty allows. Review therefore looks not at completion rates alone, but at where abandonment concentrates, which fields draw complaints, and how much recovery work error messages impose. Those entries point at the ledger's peaks, and peaks are where repairs pay.

Count the fields if you like; the number is easy and almost meaningless. Read the ledger instead — recall, search, decide, redo — and lighten the heaviest field first. Forms are abandoned at their maximum, and they are fixed there too.
