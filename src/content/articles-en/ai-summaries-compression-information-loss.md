---
title: "What Disappears When AI Summaries Make Information Shorter?"
socialTitle: "AI summaries hide what was compressed away"
description: "Do shorter AI summaries quietly drop the exceptions that matter? NIST's confabulation risks and OECD transparency principles point to summaries that show their cuts."
publishedAt: 2026-10-23
category: "World Frictions"
tags:
  - "World Frictions"
  - "Generative AI"
  - "Summarization"
  - "Information Design"
author: "Tsuyoshi Hadano"
draft: false
featured: false
sourceUrl: "https://airc.nist.gov/"
cta: editorial
audiences:
  - "general"
section: "world-frictions"
industry: "other"
series: "world-frictions"
contentType: "opinion"
---

The short answer is that the shorter an AI summary gets, the more easily the exceptions that matter disappear. Not because the AI means harm, but because information compression is an act of selection, and exceptions, caveats, and uncertainty are the first things that look like obstacles to brevity. The problem is not that summaries are short. It is that readers cannot see what was cut. This piece uses NIST's Generative AI Profile and the OECD AI Principles to examine how AI summaries lose exceptions, and how information design can make the cuts visible.

Consider a meeting built on a three-line summary at the top of a document. Everyone argues from those three lines. A sentence later in the source — "this result does not hold under the following condition" — never reaches anyone's eyes. The discussion flows smoothly and a decision is made. The exception surfaces only when execution begins and the premise collapses. The real danger of a summary is not the error itself. It is that the summary also removes the cue that would have made anyone notice the error.

## A summary shows only what remains — the cut material has no table of contents

An AI summary presents what survived, neatly arranged. What was removed comes with no table of contents and no footnote. In a long original document, a reader can still catch the sentence that begins with "however", or pause at the caveat that something is unconfirmed. After compression, that friction has been removed in advance. Readability is often just another name for the removal of friction.

That is the quiet irony of summarization as information design. A sound judgement needs more than the skeleton of a conclusion. It needs the conditions under which the conclusion holds, where certainty ends and inference begins, and to whom the conclusion does not apply. Exceptions and caveats are not decoration on a conclusion; they are its scope. The shorter the summary, the smoother the prose — and the thinner the boundary line that marks where the conclusion stops being true. A conclusion with no visible boundary reads as if it applied everywhere. What is easy to overlook is that cut material has no table of contents. The quality of what remains can be evaluated, but a vanished exception never even becomes an object of evaluation. Brevity is visible; disappearance is not.

## Three routes by which exceptions vanish: dropped conditions, inflated certainty, severed sources

Exceptions disappear from AI summaries through three main routes. The first is dropped conditions: "valid except in case A" becomes simply "valid", because conditional clauses lengthen sentences and compression discards them easily. The second is inflated certainty: phrases such as "may be effective" or "in some cases" are trimmed away, and the summary ends up sounding more definite than the source. The evidence shrinks while the voice gets louder. The third is severed sources: once a summary circulates on its own, detached from the original, readers lose the very route by which they could check what was omitted.

NIST AI 600-1, the Generative AI Profile, describes information integrity as a property of information that distinguishes fact from opinion and inference, acknowledges uncertainties, is transparent about its level of vetting, and can be linked to its original source. Measured against that standard, the problem with summaries is plain. An AI summary that strips out uncertainty and cuts the path back to the source may have lowered its integrity by exactly the amount it gained in brevity. The quality of information compression cannot be measured by the percentage of characters removed. It should be measured by whether the distinction between fact and inference, and the marking of uncertainty, survive the compression.

## The confabulation NIST names, and the speed at which summaries carry error

NIST AI 600-1 lists twelve risks unique to or exacerbated by generative AI. One of them is confabulation: the production of confidently stated but erroneous or false content, arising from the way generative models approximate the statistical distribution of their training data to predict the next word. NIST also notes that outputs can include confabulated logic or citations that make a wrong answer look justified.

This risk bites hardest in summaries. NIST gives the example of a confabulated summary of patient information that could lead doctors to incorrect diagnoses or wrong treatments, and stresses monitoring where generative AI is integrated into consequential decision-making. The danger of a summary error is not only its content. A misreading of an original document is slow and local; an error in an AI summary is fast and shared. Three lines at the top of a meeting document can become everyone's premise before anyone opens the source. The shorter the summary, the less reading it demands — and the faster its errors slip past verification.

Another NIST risk, harmful bias and homogenization, is relevant here too. Overly uniform outputs can themselves be incorrect, or lead to ill-founded decision-making. Minority views and exceptional cases in a source are easily absorbed into "the overall trend" of a homogenized summary. And under human-AI configuration, NIST describes automation bias — excessive deference to automated systems — as a factor that can exacerbate risks such as confabulation. The more fluent a summary sounds, the less it is doubted; the less it is doubted, the less anyone notices the missing exception.

## Read through the OECD Principles, summary quality is not brevity

The OECD AI Principles, adopted in 2019 and updated in May 2024, set out expectations for trustworthy AI. The transparency and explainability principle calls for meaningful information that helps people understand an AI system's capabilities and limitations, and information on the data, factors, processes, or logic behind an output so that those affected can understand it and challenge it. The accountability principle calls for traceability in relation to datasets, processes, and decisions. The human-centred values principle includes safeguards such as capacity for human agency and oversight.

Applied to AI summaries, these principles give a clear yardstick. A summary that cannot be traced back to its source, that does not reveal which exceptions were cut, and that offers no route to challenge an error falls short on transparency and accountability, however fluent it reads. The NIST AI Resource Center (AIRC) supports operationalization of the AI Risk Management Framework and offers access to resources that assist in the testing, evaluation, verification, and validation of AI. For summaries, that suggests evaluating not only fluency but whether exceptions and caveats survive compression. In information-design terms, a summary should be verifiable compression, not merely a short text.

## Designing summaries that show their cuts — reversibility as a specification

How, then, should an AI summary be designed so that important exceptions do not disappear? The key is reversibility: the ability to return to what was omitted. For summaries used in consequential decisions, the source link and relevant passage, the major caveats, and the unresolved points should remain in the same place as the summary itself. A note saying "please refer to the original" with no link to it is a building with exit signs but no exit. Politeness does not fill the absence of a route.

In practice, caveats and exceptions can be held outside the compression target and displayed alongside the summary: the conclusion on one side, the conditions under which it fails on the other. Unresolved points should be labelled as unresolved, restoring the level of certainty into the summary itself. Evaluation should track the retention rate of exceptions rather than the compression rate — of the exceptions, caveats, and uncertainties in the source, how many survived? That measure is less glamorous than fluency scores, but it measures what a summary is worth as decision material. Operationally, consequential decisions should not be approved on an AI summary alone; the relevant passage of the source should be checked. A summary is an entrance, not a substitute for the decision document.

## Making something shorter is not the same as making it disappear

So, do shorter AI summaries lose the exceptions that matter? They are prone to. Dropped conditions, inflated certainty, and severed sources are built into how information compression works. NIST names confabulation and information integrity as risks, and the OECD asks for transparency, explainability, and traceability, precisely because fluent output can lose verifiability as it gains polish.

The remedy, though, is not longer summaries. It is summaries that show their cuts: exceptions and caveats retained, a route back to the source preserved, unresolved points labelled as unresolved. Such summaries deliver brevity and decision material at once. Shortening is an achievement of information design; deleting is not. Evaluation of a summary should start not from what remains, but from what disappeared. A summary should be judged not by the reading time it saved, but by whether it saved that time without lowering the quality of the judgement that followed.

## Sources: NIST's Generative AI Profile and the OECD AI Principles

The account above of AI summaries and information compression is based on the following primary sources. The descriptions of confabulation, information integrity, homogenization, and automation bias follow NIST AI 600-1; the principles of transparency, explainability, and traceability follow the OECD AI Principles.

- NIST AI Resource Center
  https://airc.nist.gov/
- NIST Generative AI Profile (NIST AI 600-1)
  https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf
- OECD AI Principles
  https://oecd.ai/en/ai-principles
