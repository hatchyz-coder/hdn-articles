---
title: "Convenient for Whom? Accessibility as a Design Condition"
socialTitle: "Convenience is not universal"
description: "A fast interface is not convenient if keyboard or screen-reader users cannot finish. WCAG 2.2 and EU law show accessibility as a design condition."
publishedAt: 2026-10-04
category: "World Frictions"
tags:
  - "World Frictions"
  - "Accessibility"
  - "UX"
  - "Digital Design"
author: "Tsuyoshi Hadano"
draft: false
featured: false
sourceUrl: "https://www.w3.org/TR/WCAG22/"
cta: editorial
audiences:
  - "general"
section: "world-frictions"
industry: "other"
series: "world-frictions"
contentType: "opinion"
---

Convenient for whom? A digital service can be fast and polished, yet offer no convenience at all to someone who navigates by keyboard or relies on a screen reader. When accessibility is postponed, the audience for convenience quietly shrinks to people who can operate the interface exactly as imagined. UX measured only on the average user never counts the experience of people who could not complete the task. This article treats accessibility not as an add-on, but as a condition set at the start of digital design.

Picture someone at a ticket machine on a rainy day, both hands full with an umbrella and bags, facing a screen that assumes touch. For that person, the speed of the interface is irrelevant. If one-handed operation fails, the convenience never arrives in the first place. The same holds on the day a broken arm rules out one hand, on the morning glasses are lost, and in bright sunlight that washes the screen white. Whether a service still works on the day conditions deteriorate is the real measure of its convenience.

## A mouse-first idea of convenience selects its users at the entrance

W3C's introduction to web accessibility states that the Web is fundamentally designed to work for all people, whatever their hardware, software, language, location, or ability. Badly designed websites and tools, by contrast, create barriers that exclude people. A missing accessibility provision is therefore not a shortfall in the user. It is the digital product selecting its users at the entrance. A service that advertises convenience while filtering people out at the door has a problem that begins before the first click.

Nor is this only about disability. W3C notes that accessibility also helps people using small-screen devices, older people with changing abilities, people with temporary limitations such as a broken arm or lost glasses, people in bright sunlight or environments where audio cannot be heard, and people on slow connections. Widening the audience for convenience is not special treatment. It is a response to the fact that the conditions of digital use shift every day. A design that only works with two free hands, good light, and a fast network is not a narrow design. It is a design that has not looked at ordinary life.

## WCAG 2.2 asks for testable conditions, not good intentions

To keep accessibility from dissolving into goodwill, W3C's WCAG 2.2 provides testable success criteria. Four principles — perceivable, operable, understandable, and robust — support 13 guidelines and criteria at conformance levels A, AA, and AAA. WCAG 2.2 adds criteria on focus not being obscured, alternatives to dragging movements, minimum target size, consistent help, redundant entry, and accessible authentication, with improvements aimed at cognitive and learning needs, low vision, and mobile use.

The important point is that accessibility is written as conditions that can be tested. Digital convenience can be audited against criteria, not just admired as an interface. At the same time, WCAG 2.2 itself states that even content conforming at the highest level, AAA, will not be accessible to people with all types, degrees, and combinations of disability. Meeting the criteria is a starting line, not a certificate of universal convenience. A green checklist no more guarantees that everyone can use a service than a health-check score guarantees a marathon finish.

## Running the same flow by keyboard and screen reader exposes false convenience

A practical accessibility test is to run the same flow under different conditions of use. W3C's introduction gives plain examples. Images need equivalent alternative text so information reaches people using a screen reader. All functionality should be available from a keyboard, without relying on a mouse. Audio needs a text transcript so its information reaches people who cannot hear it. An error shown by colour alone tells a user who cannot distinguish that colour nothing about what went wrong. Colour can decorate; it cannot explain.

These checks are UX evaluation, not a separate discipline. A screen where keyboard focus disappears is a signpost that manufactures lost users. A button whose purpose is not announced by a screen reader is an unlabelled switch on a machine. Digital convenience should be measured not only by speed under default conditions, but by whether people still reach the same destination when conditions change. Postponed accessibility is always the first thing cut from that second, harder measure of convenience.

## Postponed accessibility sends its bill to support desks and workarounds

Deciding to postpone accessibility does not remove its cost. It changes the address the bill is sent to. Users who cannot operate a service call a support line, ask family or colleagues to act for them, or return to paper procedures. Operators absorb exception handling and manual corrections. UX metrics on the screen can improve while human reconciliation work grows off-screen, which means convenience has moved rather than increased. The cost of postponement returns as a support ticket. There is a structure here that is easy to miss. People who could not operate the service never enter the denominator of the completion rate. Those who abandon the flow disappear before they can be counted as failures, so UX metrics keep improving on an average drawn only from people who got through. The statistics of convenience are numbers recorded after the entrance has already done its selecting.

W3C states that incorporating accessibility from the very beginning of a project is the most efficient and effective approach, precisely because it avoids going back to redo work. It also states that no evaluation tool alone can determine whether a site meets accessibility guidelines; knowledgeable human evaluation is required. A digital production plan that promises to "add accessibility later" resembles quoting for a step-free entrance after the building is finished. It can be done. Not building the step in the first place is cheaper and more reliable. Postponement is deferral wearing the costume of savings.

## The European Accessibility Act shows why retrofitting runs out of road

In Europe, accessibility is already a matter of law. The European Accessibility Act, Directive (EU) 2019/882 of 17 April 2019, sets accessibility requirements for products placed on the market after 28 June 2025 and services provided to consumers after that date. Its scope includes payment terminals and self-service terminals such as ATMs, ticketing machines, and check-in machines. The directive also treats people with functional limitations broadly, including older people, pregnant women, and travellers carrying luggage, positioning accessibility as a normal condition of the market.

What the law demonstrates is a shift in status. Postponed accessibility has moved from a task for someday to a condition of being allowed to sell. For digital service providers, convenience design is no longer only a matter of UX taste; it is part of market entry. The target of criticism here is the mechanism, not the user. A design that expects users to improvise their way over barriers is, in regulatory terms, a design that keeps some people out of the market. The room left for postponing accessibility narrows every year.

## Restoring accessibility as a design condition changes the subject of convenience

So: convenient for whom? The answer depends on whether accessibility was set as a design condition. In practice, run the main flows with keyboard operation, screen reading, zoom, and non-colour cues, and record where each one stops. Check the results against WCAG 2.2 criteria, and add human evaluation instead of stopping at automated tool output. Fix the screens where support enquiries concentrate, so improvements in convenience become observable in user experience.

The evaluation frame must change as well. Alongside processing speed and completion rates, count the experience of people who could not operate the service at all. Strong UX numbers with a flow that fails under specific conditions describe unfinished convenience. Accessibility is not a courtesy appended to a finished product. It is the first design question that decides whose convenience counts. Convenience should be measured not by the average on a good day, but by who is still standing when conditions worsen. Postponed accessibility always returns in one of two forms: as extra work for the people it excluded, or as a condition imposed by the market.

## Sources: W3C WCAG 2.2, the European Accessibility Act, and W3C's accessibility introduction

- W3C Web Content Accessibility Guidelines 2.2
  https://www.w3.org/TR/WCAG22/
- European Accessibility Act
  https://eur-lex.europa.eu/eli/dir/2019/882/oj
- W3C Introduction to Web Accessibility
  https://www.w3.org/WAI/fundamentals/accessibility-intro/
