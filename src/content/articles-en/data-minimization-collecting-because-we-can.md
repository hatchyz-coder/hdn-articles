---
title: "Just Because Data Can Be Collected Does Not Mean It Should Be"
socialTitle: "The hidden cost of collecting data just in case"
description: "Data collected just in case brings duties to explain, protect, and delete it. GDPR Articles 5 and 25 show why minimization is a governance decision, not a storage setting."
publishedAt: 2026-10-30
category: "World Frictions"
tags:
  - "World Frictions"
  - "Privacy"
  - "Data"
  - "Governance"
author: "Tsuyoshi Hadano"
draft: false
featured: false
sourceUrl: "https://eur-lex.europa.eu/eli/reg/2016/679/oj"
cta: editorial
audiences:
  - "general"
section: "world-frictions"
industry: "other"
series: "world-frictions"
contentType: "opinion"
---

At the reception desk of a clinic, I was handed a first-visit form and my pen stopped. Address and phone number made sense, and I had already shown my insurance card. But "employer" and "household composition" were marked as required fields too, and nothing on the paper said why a visit for a cold needed my employer's name. There was a queue behind me, so instead of asking, I filled them in, like most people do. On the way home, it was those fields that stayed with me — because their purpose had been written nowhere.

The same scene repeats in membership sign-ups and app registrations. For the person handing the data over, it takes a moment. For the side collecting it, the obligation to manage it starts that same day. Every additional field adds one more thing to explain, to protect, and eventually to delete. Data collected because it might be useful later becomes a management obligation the moment it is collected. So should everything collectable be collected? Article 5(1)(c) of the GDPR, the EU General Data Protection Regulation, states the data-minimization principle in one sentence: personal data shall be adequate, relevant, and limited to what is necessary in relation to the purposes for which they are processed. Read as a privacy virtue, the principle sounds polite. Read as a governance ledger, it has teeth.

## "Just in Case" Is Not the Name of a Purpose

Data minimization cannot be judged on its own, because necessity only means something against a purpose. Article 5(1)(b) of the GDPR, the purpose-limitation principle, requires personal data to be collected for specified, explicit, and legitimate purposes and not further processed in a manner incompatible with those purposes. Article 5(1)(c) then applies three tests. Data must be adequate, sufficient to achieve the purpose; relevant, rationally connected to it; and limited to what is necessary, no more than the purpose requires. Too little data fails the purpose. Unrelated data has no reason to exist. Related data beyond the necessary amount still fails minimization.

The OECD Privacy Guidelines follow the same order. The Collection Limitation Principle states that there should be limits to the collection of personal data, obtained by lawful and fair means and, where appropriate, with the knowledge or consent of the data subject. The Purpose Specification Principle requires purposes to be specified not later than the time of collection, with subsequent use limited to those purposes or compatible ones specified on each change of purpose. "Just in case" specifies no purpose at all. The only use guaranteed for just-in-case data is just-in-case storage. The first answer to whether everything collectable should be collected is therefore simple: data whose purpose cannot be named has no reason to be taken.

## Every Dataset Held Creates Work to Explain, Protect, and Delete

Treating data minimization as privacy etiquette hides the operational bill. The more data an organization holds, the more governance work it owes. Article 5(1)(e), storage limitation, requires personal data to be kept in a form permitting identification for no longer than is necessary for the purposes of processing. Article 5(2), accountability, makes the controller responsible for the principles in Article 5(1) and able to demonstrate compliance with them. In practice, every data field needs a defensible account of its purpose, retention period, who can access it, and the conditions under which it is deleted.

Run that test field by field: can each one be explained in a single line covering purpose, retention, access, and deletion? A field that cannot be explained is not being governed; it is being warehoused. Storage looks cheap, but the accountability invoice is not, and it tends to arrive all at once, on the day of a breach notification or an access request. The wider the data held, the wider the impact of an incident and the wider the explanation owed to the people concerned. Data minimization is therefore not primarily a principle that shrinks analytical possibilities. It is a principle that reduces future governance burden in advance. What should be collected in full is not the data. It is the reason for each field.

## The Default Setting Is Doing the Collecting

Collecting everything collectable is usually not a technical necessity. It is a default. Article 25 of the GDPR addresses exactly this. Paragraph 1, data protection by design, requires the controller, both when determining the means of processing and during the processing itself, to implement appropriate technical and organisational measures, such as pseudonymisation, designed to implement data-protection principles such as data minimization in an effective manner. Paragraph 2, data protection by default, requires measures ensuring that by default only personal data necessary for each specific purpose are processed. The obligation applies to the amount of data collected, the extent of processing, the period of storage, and accessibility, including that data are not made accessible to an indefinite number of persons without the individual's intervention.

Required form fields, analytics tools collecting at their factory settings, logs retained without expiry: each is a default chosen by someone, or inherited by no one in particular. The privacy notice may run to pages of careful prose while the form silently asks for everything. That gap is the friction at the center of data minimization and just-in-case collection. Governance shows up not in the thickness of the policy document but in the design of the defaults. What is easy to overlook is that much of the collection volume is not anyone's decision at all — it is inherited default settings. Form fields and analytics tools at their factory settings persist long after whoever set them has moved on. Data minimization is, before anything else, the work of auditing those defaults. Setting the default to "collect only what is necessary" is a management decision that reduces accountability exposure before it is a courtesy to users.

## Collecting Less Also Makes the Data More Accurate

Data minimization is not only about volume. The OECD Data Quality Principle states that personal data should be relevant to the purposes for which they are to be used and, to the extent necessary for those purposes, accurate, complete, and kept up to date. Data nobody uses does not get updated. It ages in place, turns into analytical noise, and eventually supplies both correction work and material for wrong decisions. Collecting less is a governance practice for data quality as much as for privacy.

The NIST Privacy Framework, version 1.0 released in 2020, is most useful here not as a catalogue of functions but as a single yardstick: can an organization actually inventory what it holds? Data that has not been inventoried cannot be minimized or deleted. The starting point of data minimization is not the courage to refuse collection. It is the ability to say what you hold. Data that cannot be accounted for has lost its justification on privacy grounds and on quality grounds alike.

## Three Questions Decide Whether to Collect

In practice, data minimization comes down to three questions per field. Is this data necessary for a purpose that can be named? Can the purpose be achieved without it? When, and under what conditions, will it be deleted? The GDPR's principles are commonly read to mean that personal data should be processed only where the processing cannot reasonably be carried out in another manner, and that anonymous data are preferable where possible. Analysis that works on aggregates does not justify holding person-level records.

Periodic review closes the loop. Data whose purpose has ended, and data that has gone stale, become deletion candidates under storage limitation and accountability. The one-line test applies throughout: purpose, retention period, access, deletion conditions. A field that cannot pass it should either stop being collected or have its purpose decided properly. Should everything collectable be collected? What should be collected in full is the explanation for each field. Collection without that explanation is just pre-purchasing governance burden at tomorrow's prices.

The same yardstick works for the person handing data over. A field marked required whose use is explained nowhere is a field where the collecting side has not drawn its line. Those few seconds when a pen or a finger pauses at a reception desk or a screen are not just a feeling; they are a signal that the explanation of purpose is missing. Collectors should be able to state the reason for each field in one line. The rest of us can learn to notice the fields where that line is nowhere to be found. The line only works when it is drawn on both sides.

## Decide How It Will Be Deleted Before Collecting It

Data are an asset and, at the same time, a continuing management obligation. More data can expand what analysis is possible, and it expands in equal measure the duties to explain, protect, and delete. Data minimization puts both sides on the same drawing: name the purpose, limit collection to what is necessary, set defaults to collect only that, and decide the deletion path before the first record arrives. Protecting privacy and lightening governance are not in conflict. Data that is not held cannot leak, cannot go stale, and never needs explaining. Only data never collected is exempt from future accountability from the very start.

Just because data can be collected does not mean it should be. The organizations that compete on data will be the ones that can draw the line field by field, competing not on the volume of what they hold but on the discipline of what they use. The next time a form is handed across a reception desk, a pen that does not stop at the employer field will be evidence that the purpose arrived first. If it stops, the line has not been drawn yet.

## Sources: GDPR Articles 5 and 25 and the NIST and OECD Privacy Principles

The discussion of data minimization, privacy, and data governance above is based on the following primary sources.

- EU General Data Protection Regulation, Regulation (EU) 2016/679 (Articles 5 and 25)
  https://eur-lex.europa.eu/eli/reg/2016/679/oj
- NIST Privacy Framework, version 1.0
  https://www.nist.gov/privacy-framework
- OECD Privacy and Data Protection (Collection Limitation, Data Quality, and Purpose Specification Principles)
  https://www.oecd.org/en/topics/sub-issues/privacy-and-data-protection.html
