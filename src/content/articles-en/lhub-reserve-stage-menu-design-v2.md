---
title: "全員に同じ入口を見せない — Practical Workflow Design"
description: "A menu is a signpost from the reader's current stage to their next action, not a catalogue: one primary action per stage, a signal when the stage advances."
publishedAt: 2026-10-23
updatedAt: 2026-10-23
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
Do not show everyone the same entrance. Nobody is proposing velvet ropes and tiers here. The point is to convert the menu in LHub or LINE operations from a catalogue of capabilities into station signage: from where this visitor stands, here is the next step. First-time visitors and returning visitors need different information, and a menu that ignores that difference manufactures hesitation at scale, one wrong platform at a time.

## The first screen that sends a newcomer away

Imagine a first-time visitor opening the menu. The buttons address people who already hold a booking, people confirming an existing application, people eligible for a members' procedure. Not one button speaks to someone who has just arrived, question in hand and no history behind them — so the screen gets closed. The service did not lack functions in that scene. It lacked a single, obvious next step for the person actually standing there, ticketless, looking for the right gate.

Follow a few visitors through the menu and the traces are unmistakable: backtracking, and taps that lead nowhere. Show every stage the same entrances and confusion multiplies with the number of stages. Adding buttons looks generous, but a signpost listing every destination in the region has quietly stopped giving directions. Railway stations learned this long ago: the board shows departures from this platform, not the national timetable.

## One primary action per stage

Stage-based menu design begins by naming, for each stage, the one action that stage most needs. Someone arriving for the first time needs the consultation or booking route, unmissable. Someone holding a booking needs confirmation and change routes instead. Someone returning for the fifth procedure needs the shortcut past everything they already know. The primary action for the visitor's stage appears first; everything else steps back. A stage whose primary action cannot be named is a stage whose entrance design is unfinished.

Draw stage boundaries around the visitor's situation, never around the org chart. Department names and internal processing steps fail as stage labels for a simple reason: visitors cannot tell which one describes them. Name stages in words visitors can apply to themselves — just arrived, application sent, first procedure finished — and choose each primary action by asking what a person at that stage wants to do next. The menu is a map drawn from the visitor's position, not an organization chart with buttons.

## Drawing the stage map on one page

A practical exercise: draw the stage map on a single page before touching any settings. Each column is a stage, headed in words a visitor would use about themselves. Each column holds exactly one primary action, the signal that moves a visitor to the next column, and the fallback if the stage guess is wrong. Columns that cannot be filled in expose unfinished design more honestly than any settings screen. If two adjacent columns end up with the same primary action, merge them; the map is telling you the distinction exists only in the operator's head. The finished page becomes the reference every later menu change is checked against, pinned above the desk where menu changes are made.

## Example labels, tested against visitors

Stage labels live or die by whether visitors recognize themselves in them. "Members" fails the test for a visitor unsure whether a past booking made them one. "Already booked? Confirm or change here" passes, because the visitor can answer the question from memory. "First time here? Start with a consultation" passes for the same reason. Test candidate labels cheaply: show the menu to five people unfamiliar with the service, describe a situation — "you booked last week and need to move the date" — and watch where their finger goes. Hesitation longer than a few seconds marks a label written in the operator's dialect. Five visitors will not produce statistics, but they will reliably expose labels that only the staff can parse.

## Signal the advance, keep the way back

Stage-based entrances need a visible signal when the stage changes. A completed application brings confirmation routes to the front; a finished first procedure changes what the menu leads with. Without such signals, visitors keep hunting for the entrance they used last time, unaware that their stage has moved — like passengers returning to a platform their train no longer uses. Stage transitions belong in the visitor's view, not only in back-office records.

The way back matters as much. A visitor who entered through the wrong stage's door must be able to return and choose again, and secondary entrances should remain findable rather than hidden. Stage-based presentation is an ordering, not a concealment. Hiding entrances turns every misjudgment of stage into a dead end, and misjudgments are guaranteed.

## The visitor who belongs to two stages at once

Stage systems assume each visitor occupies one stage, yet real visitors straddle boundaries: an existing customer booking a first appointment of a new kind, a returning visitor whose application lapsed last spring. Forcing such visitors into a single stage's entrance hides the other half of what they need. The practical remedy is adjacency: from any stage's primary entrance, the neighbouring stages' primary actions remain one visible step away, labelled in the visitor's words. Adjacency costs a little visual calm and buys resilience against every classification error the system will inevitably make. A menu that tolerates straddling visitors is not less designed; it is designed for the population that actually exists.

## Decide the default for undetermined visitors

Every stage system meets visitors whose stage cannot be determined. Serving them the most restrictive stage's entrance is an abdication disguised as caution. The default should be the newcomer's entrance, offering both the route to a consultation and a route to check one's own status, so the visitor can declare their stage themselves.

Self-declaration deserves its own visible line: "Already applied? Start here." One sentence of that kind does the work of a detection mechanism for many visitors. However refined the detection becomes, some visitors will remain undetermined, and the pair of a safe default plus a self-declaration route converts detection failure from a dead end into a small detour. A stage design without an undetermined case is unfinished, however elegant its columns look.

## Watching visitors reverse direction

Backtracking leaves traces an operator can read without any analytics platform. Note which buttons get pressed and immediately abandoned, which entrances visitors enter and exit within seconds, and where the "back" behaviour clusters. Group the traces by stage. A cluster of reversals at one stage's entrance usually means its primary action is wrong for the visitors arriving there — or that its label promises something the destination does not deliver.

Work through the traces in a fixed order. First, relabel: does the button say what the visitor would call the action? Second, reorder: is the primary action actually first for that stage? Third, only if both hold, reconsider the stage split itself. Most menus improve at step one. Rewriting a label in the visitor's words costs an afternoon; redrawing the stage map costs a quarter. Spend in that order.

Judge the menu by movement, not by button count: less backtracking, fewer taps that lead nowhere, more visitors reaching their stage's primary action. Persistent backtracking rarely indicts the visitor. It usually means the stage split or the primary action choice does not match how visitors see their own situation. Improve one stage at a time. Narrow its primary action to one, rewrite the stage name in the visitor's words, install the undetermined default. Small edits keep cause and effect readable. Log each change and watch how arrival at the primary action moves; that log is how menu design accumulates local knowledge.

## Four visitors, one menu, ninety seconds

Time four arrivals against the same menu. The newcomer, phone in hand outside the station: consultation route found in six seconds, because it sits first and says what it is. The applicant who sent documents yesterday: status check found in nine seconds, labelled in the words of the confirmation message they received. The booked visitor whose train just stopped: change route found in eleven seconds, one tap from the booking confirmation. The regular on their fifth procedure: the usual shortcut in four seconds, past every beginner signpost. Ninety seconds total, no backtracking. Run the same test against a menu showing everyone everything, and the four times stretch past a minute each, with two visitors giving up. The stopwatch is a crude instrument, but it measures exactly what stage-based signage claims to improve.

## The menu as visitors describe it

Ask visitors to describe the menu back and their words reveal the stage map's health. Healthy descriptions sound like directions: "The top button was for booking, so I tapped that." Unhealthy ones sound like inventories: "There were lots of buttons, I think one of them was for bookings." The inventory answer means the visitor saw a catalogue where signage should have been. Collecting these descriptions costs little — a question at the desk, a line in a follow-up message — and they catch failures that tap data misses, because a visitor can eventually find the right button while still experiencing the menu as a warehouse. Stage design succeeds when visitors describe routes, not lists.

## Menus age: stages drift while buttons stay

A stage map drawn once will quietly expire. Services add procedures, visitors' habits shift, a campaign brings a wave of newcomers whose first action differs from the established pattern. The buttons, meanwhile, sit exactly where last year's decisions left them. Schedule a periodic walk of the map: for each stage, is the primary action still the one visitors at that stage actually seek? Backtracking traces answer this without guesswork. A stage whose visitors consistently detour through a secondary entrance is announcing that its primary action has been overtaken by reality. Redrawing one column of the map per review keeps the menu aligned with the service it introduces, instead of preserving the service as it was when the menu was built.

## Classify visitors with the lightest touch available

Stage detection earns its keep with the minimum of information: just enough to choose an entrance, nothing collected out of curiosity. Finer detection demands more personal data, and with it a wider surface to protect. Three or four stages are usually enough; beyond that, extra stages stop producing different primary actions and start producing only extra classification work. Prefer a dependable escape route for misjudgment over ever-finer detection.

Only after the map exists should anyone check the tooling. Stage-based display built on a segmentation capability the account cannot use turns into a missing entrance for exactly the visitors the map was drawn for. Define stages and primary actions as policy first; afterwards, verify against current product references which display mechanisms can express them. Write the definitions down, too — stage meanings held as tacit knowledge dissolve at the first staff handover.

## The button nobody pressed

Every menu audit finds one: a button pressed by almost nobody, kept alive by somebody's memory of why it was added. Ours was a procedure shortcut for a service discontinued two springs ago. It occupied the second slot for newcomers — prime signage space — while the consultation route sat fourth. Removing it changed newcomer arrival times more than any label rewrite that quarter. The lesson generalizes: stage maps should include a retirement rule. Any entrance whose stage's visitors have stopped using it for a full quarter gets demoted or deleted at the next map walk, however fond its author remains. Signage space is finite, and dead buttons tax every living one.

## Signage in the physical lobby

The digital menu has a physical twin worth copying: the lobby sign. Good lobby signs share three traits with good stage menus. They stand where the decision happens, not where the building's architect found wall space. They name destinations in the visitor's words — "Reception," "Pharmacy," "Exit" — never in department codes. And they carry an arrow, a commitment to a direction, rather than a list of everything the building contains. Teams stuck on menu wording can walk their own lobby with a notebook: every sign that made them hesitate is a lesson in what their digital entrance probably does to visitors. Buildings learned signage the slow way, over decades of lost visitors. Menus can borrow the result in an afternoon.

## Departures from this platform

A departures board does not list every train in the country. It lists the trains leaving from here, next, in the order a waiting passenger needs them. A stage-based menu is the same instrument pointed at a service: from this visitor's position, the next step, first and largest.

Hold the design to that standard. One primary action per stage. A visible signal when the stage advances. A way back that never disappears. A safe default for the visitor whose stage nobody can determine, plus one line inviting them to declare it themselves. A menu meeting those four conditions stops being a catalogue of everything the service can do and becomes what signage has always been: directions, posted where the traveller actually stands.
