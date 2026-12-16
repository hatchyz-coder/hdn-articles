---
title: "自動応答で抱え込まない — Practical Workflow Design"
description: "Automated replies fail not on unanswerable questions, but when answers keep coming and nothing is noticed. Set graduation conditions so exceptions reach a person."
publishedAt: 2026-10-29
updatedAt: 2026-10-29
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
Replies that decline to hoard exchanges get designed around something other than automation's raw capability. What counts is deciding, beforehand, the instant automation must release its grip. An automated reply with a vague graduation line keeps answering long after the exchange has outgrown it. Consultations that templates cannot resolve lose their place to go not because features are lacking, but because no graduation signal was ever defined. In LHub and LINE workflow design, the human takeover point is fixed before automation's territory is drawn.

## The same template, three times in one night

Picture a user writing at 11 p.m. about a booking that will not go through. Standard guidance comes back from the automated reply. A second attempt describes the error differently; identical guidance returns in marginally altered words. A third message, shorter and hotter, gets the same guidance again. By morning the user has concluded that nobody is there — which, in every way that matters, is true. The automation did not fail to answer. It failed to notice that answering had stopped working.

That noticing is the graduation signal, and it can be designed. Repetition is the clearest signal: the same intent returning after a template answer means the template did not resolve it. So is escalation in tone, a question that mixes two topics the templates treat separately, any mention of money already paid, health, or distress, and any case where the user's words match no template with confidence. Every such signal is a miniature ceremony marking the same fact — this exchange has outgrown the automated reply, and a human being belongs in it now.

## Graduation conditions, written before launch

Into the design documents go the graduation conditions, ahead of template number one — never into an apology composed once the first complaint arrives. A workable set names the signals (repetition, mixed topics, low matching confidence, sensitive subjects), the threshold for each (how many repetitions, which subjects always graduate), and what graduation delivers: a person, within a stated time, with the conversation history attached. Nobody should be made to retell their story to the human who takes over; the thread travels with the handover.

The conditions also need a public face. Users who know that a person will appear when the templates stop helping behave differently: they describe their problem more patiently, because the system has promised not to trap them. A graduation line stated as a commitment — "if our automated answers do not resolve this, a staff member will take over" — is not a confession of weakness. It is the feature that makes the automation trustworthy enough to use.

Writing the list down matters because it survives staff changes and vendor updates. Templates get edited, models get swapped, but the card on the wall keeps saying what this clinic's automated reply will never claim. A graduation line that exists only in configuration files will drift; a graduation line stated as a public commitment to users holds its shape.

## The first human sentence

Graduation succeeds or fails in its first human sentence. "Thank you for contacting us" restarts the exchange from zero and tells the user their three messages were wasted. The first human sentence should prove the thread was read: name the problem back, state what will happen next, and give a time. "I can see the booking error persisted after two attempts; I am checking your reservation directly and will confirm within the hour." That sentence does three jobs at once — it acknowledges, it acts, and it sets an expectation the clinic can be held to.

There is a staffing corollary that graduation design often forgets: people who receive graduated cases need the authority to act on them. A handover that lands on someone who must still ask permission for every remedy merely relocates the loop. The graduation line and the authority line should be drawn together — the person who takes over should be able to resolve the ordinary run of graduated cases without a second escalation. Otherwise users learn that even the human is a doorway to another queue, and the trust the boundary was built to earn drains away at the final step.

## Sentences the automation must never say

Every graduation design needs its forbidden list: sentences the automated reply must never produce, however confident the match. It must never claim a booking is confirmed when it has only received a request. Pronouncing on medical suitability, on fees for one particular person, or on anything demanding individual judgment is forbidden to it. Promising a callback hour that staffing cannot honour is likewise forbidden. And it must never say "as an AI" apologies that perform humility while continuing the loop; the honest move is graduation, not theatre.

LHub and LINE capability limits find their home on that same forbidden list. Grant the system no capability the vendor has not documented and the contract has not promised. Reading intent with certainty, untangling exceptions, sustaining a conversation across several days — all of that stays on the human side of the boundary until verification proves otherwise. Designing the boundary around verified capability, rather than hoped-for capability, is what keeps the graduation promise keepable.

## Boundaries age; review the graduations

Graduation also has a tempo. A case that graduates after three template loops arrives with its frustration compounded; the same case graduating at the first signal arrives merely unfinished. Signal thresholds therefore deserve tuning like any other instrument: too eager, and people drown in cases the system could have closed; too patient, and users pay the loop tax. The tuning evidence sits in the graduated cases themselves — how many loops preceded each graduation, and how the first human sentence had to work to repair them. Count the loops, and the threshold finds its level.

Reviews ought likewise to hunt the mirror-image failure — cases that never graduated although they should have. Users who simply stop writing are invisible in most dashboards, yet they are the boundary's most honest critics. Sampling abandoned threads — exchanges that ended mid-loop with no resolution and no graduation — shows where the signals are deaf. A boundary reviewed only through its successes will always look well-placed.

## Graduation at night and on holidays

The boundary is tested hardest when staffing is thinnest. A graduation promise of "a person will take over" means little at 2 a.m. unless the design says what happens then: the case is queued with its history, the user is told plainly when a person will read it, and anything urgent-sounding is routed by rules written in advance rather than improvised by a sleepy on-call. Honest night-time wording — "a staff member will review this from 9 a.m.; if your matter is urgent, here is the route" — preserves trust far better than an automated pretence of presence.

Long holiday closures merit identical explicitness. Thresholds tuned for ordinary weeks will misfire when replies slow down, because repetition signals fire more often when users wait longer between answers. So the graduation design needs a calendar of its own: known closures rewrite the promised response times inside the automated wording, ensuring nobody is promised a tempo the building cannot sustain. A boundary that knows what day it is remains believable on the days it is most needed.

## What the boundary protects

There is a final, quieter dividend. Staff who know the boundary will deliver graduated cases with history attached stop dreading the automated hours. They staff them willingly, read the graduated threads with curiosity instead of suspicion, and improve the templates from evidence rather than from anecdote. Put differently, the boundary's protection runs in more directions than one. It protects the automation's human colleagues from the resentment that unguarded automation reliably breeds — and a team that trusts its boundary keeps it sharper than any policy document can.

One more practice keeps the boundary honest over time: publishing, internally, a short monthly digest of graduations — how many, from which signals, with what outcomes. The digest turns the boundary from a configuration into a shared professional object that the whole team can discuss. Thresholds get adjusted in that discussion with evidence on the table, templates get retired when the digest shows them generating loops, and new staff absorb the boundary's logic by reading real cases rather than policy prose. Boundaries maintained in public, even an internal public, drift far less than boundaries maintained in settings screens.

Graduation design invites misreading as a mere limit on automation. Reverse the picture and the truth appears: the boundary is what licenses confident automation everywhere within it. Brisk, narrow templates become possible precisely because the exit stands guaranteed. Staff can trust the automated hours because they know which cases will arrive graduated, with history attached, instead of discovering them as complaints. And users can accept automated answers because the system has told them, in advance, exactly when a person will appear.

An automated reply's failure is never the unanswerable question; it is answers continuing while nothing gets noticed. Set the graduation conditions before launch, write the forbidden sentences on the wall, tune the thresholds by counting loops, and let the first human sentence prove the thread was read. Automation owns the routine; the boundary owns the trust.
