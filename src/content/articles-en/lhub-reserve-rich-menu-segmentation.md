---
title: "Not Everyone Needs the Same Menu: Contextual Rich Menus with LHub"
description: "Segmented rich menus fail quietly when segment evidence goes stale. Treat every segment as a dated verdict: name its grounds, stamp its age, plan the way back."
publishedAt: 2026-09-28
updatedAt: 2026-09-28
category: "LHub Operations"
tags:
  - "LHub"
  - "LINE Operations"
  - "Workflow"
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

The morning after signing up, she opens LINE. Along the bottom sit buttons meant for strangers: an welcome, a sign-up entry, a first-timer's greeting. Her own sign-up, finished last night, seems to have evaporated. She types "I applied yesterday, did it go through?" and stares at the receipt screen in her memory. Nothing on display is broken. The menu is simply reciting yesterday's verdict about who she is, one day after that verdict stopped being true.

## Every segment carries an expiry stamp

LHub shows rich menus that switch according to patron attributes or actions (official information: https://l-hub.info/). Switching itself is ordinary machinery. The trouble hides in the ingredients: the facts feeding each switch keep ageing as the switch keeps firing. Yesterday's prospect becomes today's newcomer. Today's newcomer finishes onboarding. A loyal regular quietly cancels. People move; a segment built from an old snapshot does not.

Think of a segment less as a mailing list and more as a jar in a pantry. A list feels done the moment it is printed. A jar demands a date on its lid. Which evidence put this person in this jar? When was that evidence gathered? Which event should empty the jar and refill it? Leave any of those blank and the contents ferment in the dark, exactly like the unlabelled jar pushed to the back of a shelf.

## Can anyone state the grounds in one breath?

Auditing a segment starts with a blunt query. Can a teammate spell out, in a single line, why this person sees this menu? "She applied on Tuesday, so the confirmation entry leads" is a living verdict. "It has probably been like that for a while" is a confession that the evidence has been lost.

Grounds too differ in strength. A finished sign-up or a settled debit anchors a segment firmly; those facts stay true till some later event overturns them. A page view or a stray tap anchors almost nothing, and its meaning thins by the hour. Weak evidence deserves a short review cycle. Strong evidence can stand till a defined event knocks it down. Pairing evidence strength with review interval is the whole craft of keeping segmented menus fresh.

With LHub rich menus, the design work therefore begins before anyone argues about button order. For each swapping term, write down the proof type and how quickly that proof spoils. Check the documented feature range at https://l-hub.info/, then attach those two notes to every term you keep.

## Build the road back ahead of you need it

Even a well-kept pantry produces the occasional spoiled jar. Somebody will land in the wrong segment; the only design question is what happens next. Can that person declare her actual situation and step back to the right doorway without begging a crew member for rescue? A self-report path — "already applied? start here" — converts a wrong verdict into a ten-second detour.

Detection matters as much as escape. The note "I applied, but the sign-up button is still showing" reads like a complaint, yet it functions as a recency alarm. Each such note timestamps a segment whose evidence expired unnoticed. Collect those alarms, trace which condition produced them, and the menu starts reporting its own spoilage. Customers always notice stale verdicts first; the craft lies in treating their confusion as an alarm system rather than noise.

## Audit the verdicts ahead of polishing the display

Menu reviews usually start with wording and button order. For segmented menus, start one layer deeper, with the verdicts themselves. Lay out a small table per segment: the evidence, the date that evidence was captured, the event that should trigger a re-judgement, and the review interval. Any segment whose row cannot be filled in is sorting people on evidence nobody can defend. Merge it, or retire the switch and let everyone share one honest doorway.

Here sits the quiet irony of splitting. Sharper conditions feel more precise, yet every added condition imports another ingredient that can spoil. Precision without recency does not produce accuracy; it produces exactly targeted mistakes. A coarse segment renewed weekly will outperform a brilliant segment renewed never.

## A Tuesday audit of three segments

Picture the audit as a kitchen-table exercise rather than a dashboard ceremony. Print three rows. Row one: "applied, awaiting first session." Grounds: the sign-up record stamped 23:14 on Monday. Spoiling event: the first session ends. Review rhythm: nightly, as sign-ups land daily. Row two: "lapsed after a renewal notice." Grounds: a renewal prompt opened twice but never acted on. Spoiling event: a debit, which can arrive any hour. Review rhythm: short, as opened-twice is weak proof wearing a confident costume. Row three: "long-standing regular." Grounds: fourteen months of settled debits. Spoiling event: a calling-off. Review rhythm: monthly, as fourteen settled debits do not evaporate overnight.

Now read each row aloud and ask the only question that matters: if this person opened LINE in the next ten minutes, would the leading button match her actual morning? The applied-but-not-started patron needs the session-day doorway: what to bring, where to park, how to move the booking. The lapsed patron needs a dignified way back that does not pretend the lapse never happened. The regular needs the shortcut she already trusts, untouched by experiments. Three rows, three different mornings, one menu quietly rotating among them — provided the evidence beneath each row is younger than the events that could overturn it.

Watch for the segment nobody can audit: the one assembled from a campaign tag applied last spring, its original purpose forgotten, its membership still steering buttons today. Orphan segments are the pantry jars with the label soaked off. The honest options are two: re-derive the evidence from current records, or empty the jar into the shared doorway. Keeping an orphan because deleting it feels wasteful is how a menu ends up greeting a ten-year regular with a beginner's welcome.

## When the grounds disagrees with itself

Conflicting signals arrive constantly. A patron books a session (strong grounds of "active") as her renewal debit fails (strong grounds of "lapsed"). A menu cannot lead with both the session-day doorway and the win-back doorway. Decide the precedence in advance, in writing, as nobody is tired: which event outranks which, and how long the outranked signal stays parked ahead of someone reviews it by hand. Precedence rules written in calm weather prevent the 23:00 ad-libbing in which whichever integration fired last wins by accident.

Conflicts too expose a subtler trap: evidence gathered for one purpose quietly reused for another. A tap on a campaign banner proves curiosity about that campaign; it proves nothing about readiness to book. Segments built from borrowed evidence inherit conclusions the evidence never supported. Keep each segment's evidence inside the question it was collected to answer, and the menu's verdicts stay defensible when a patron — or a teammate — asks why she is seeing what she is seeing.

## Three verdicts, checked against three mornings

Run the recency test against named mornings instead of abstract segments. Morning one: 08:12, a commuter who booked at 23:40 last night taps the menu on a platform. She needs the session-day trio — address, what to bring, a reschedule path — and she needs it without scrolling past a sign-up banner she has already outgrown. Morning two: 12:30, a lapsed regular of two years opens the thread after a renewal prompt. He doesn't need a beginner's tour; he needs a short, face-saving route back that admits the gap: "Welcome back — your last visit was in March; pick a slot and we'll handle the rest." Morning three: 19:05, a first-timer from a search result. She needs prices, opening hours, and one obvious booking button, with nothing that presumes a history she doesn't have.

Now grade each verdict by its evidence stamp. The commuter's segment rests on a booking record nine hours old: fresh. The lapsed regular's rests on a payment ledger whose last entry sits two years back: the verdict "lapsed" is sound, but any finer claim — price-sensitive, say, or evening-preferring — would be guesswork dressed as data. The first-timer's verdict rests on absence, which isn't evidence at all; it's a default, and defaults should be labelled as defaults in the audit table so nobody mistakes them for findings. Three mornings, three evidence grades, one menu. The menu doesn't need more segments. It needs each segment's stamp read aloud once a month, the way a pantry gets inventoried before anything reaches a plate.

## Closing: the menu was fine; the verdict had rotted

Showing everyone the same doorway is not the failure this guide argues against. The failure is showing a given person an doorway justified by proof nobody has re-examined since spring. The morning our newcomer met a stranger's menu, the display told no lie about its settings. It merely repeated a verdict past its expiry stamp.

The finding worth keeping: a segment is not a roster but a dated judgement, and judgements need renewal dates. Confirm the current feature scope at https://l-hub.info/, then take one switching condition in your own rich menu and write beside it two things — the evidence, and the date that evidence goes stale. Any condition you cannot annotate is the first one to repair.
