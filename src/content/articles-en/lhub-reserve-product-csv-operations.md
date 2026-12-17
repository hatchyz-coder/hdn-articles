---
title: "Stop Editing Products One by One: Designing CSV Operations for LHub"
description: "Bulk updates are feared for their blast radius, yet one-by-one editing keeps no record of changes. CSV operations earn trust via saved originals and small trial batches."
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

The night before a price revision, a spreadsheet fills the screen and a red pen lies beside a printout. A staffer moves down rows with one fingertip on glass, reading each line twice, whispering numbers under her breath. Two hundred products wait in the file. One wrong paste and all two hundred change at once. The fingertip stops. That hesitation is the whole subject of CSV operations: bulk updating runs fast, but its mistakes run bulk too. Editing one by one feels safer — until you count what one-by-one editing costs, and notice what it never keeps.

## One-by-one editing never ends, and keeps no trace

Fix a product name. Adjust a description. Revise a display line. Past a few dozen items, opening each product screen in turn becomes work both simple and endless. Worse, progress lives only inside the editor's head. A customer arrives, the phone rings, lunch happens — and the boundary between done and not done dissolves. The editor restarts by re-checking finished rows, because re-checking costs less than trusting memory. Fatigue here is not only volume. It is invisible progress.

Moving work into a table changes both halves of that problem. Changes get prepared in rows, reviewed as a set, applied in a unit, so progress sits visible inside the file itself. LHub's product groups are described on the official pages as supporting bulk registration and bulk updating of product information via CSV (Official information: https://l-hub.info/). Confirm documented scope there, then inspect your own catalogue work and ask which of it is already, in spirit, a table waiting to be admitted.

## The heart of bulk updating is being able to go back

Design the undo before the update. Save the file exactly as it stands before any change, date inside its name — never "final", never "final2", but a date a stranger could sort by. Add one line of record: who changed it, when, why. With those two habits in place, a mistake stops being a catastrophe and becomes an errand: put the previous file back, and the catalogue stands whole again.

Naming carries more weight than it looks. "products_20260302_before.csv" beside "products_20260302_after.csv" tells the whole story to anyone opening the folder cold: what changed, when, and where the way back sits. "products_new_fixed.csv" tells a story too — the wrong one. It announces nobody knows which file is current, including its namer. Dates sort themselves; adjectives do not. Shops naming by date stop arguing about versions, because the folder answers before arguments start.

Here sits the irony keeping shops stuck. Operations most afraid of bulk updates — everything edited by hand, one screen at a time — keep no record at all. A hand edit overwrites the old value in place. Nobody can say what the price was yesterday, who set it, or why. The supposedly careful method is the one with no way back. A table, by contrast, leaves before and after sitting side by side as files, each inspectable. Speed is the side effect people notice. The record is the substance they keep.

A way back also makes people brave in the right direction. Cheap reversal makes small trial batches thinkable: update five products, inspect results with fresh eyes, then widen. Impossible reversal means nobody trials anything, and hand-editing continues forever out of pure self-defense. Reversibility converts caution from paralysis into method. The fingertip stops whispering because the red pen has something to fall back on.

## Look at the differences before they land

Most bulk accidents are visible before they happen. A column shifted by one, prices landing in description fields. A file saved in the wrong encoding, product names turning into hieroglyphs. A required field blank down forty rows. Rows swept in that were never meant to change, because a filter ran wider than its maker thought. Every one of these shows itself in a difference view — provided somebody looks before applying rather than after.

Build the pause into procedure, in order. First, confirm the template on a handful of products: column order, encoding, required fields, which rows the update targets. Then read differences row by row, pen in hand. Only intended rows should differ, each difference the intended one. This reading is the design's load-bearing wall. A check performed after applying is no check; it is a regret with paperwork, conducted while customers read the damage.

Encoding deserves its own sentence of respect, because it fails silently and completely. A file saved in the wrong character encoding produces no error; it produces a catalogue of garbled names that look, at a glance, like data. Trial batches exist partly to catch exactly this: five products updated, five names inspected letter by letter, before identical garbling can reach two hundred. Stray spaces in codes and numbers stored as text belong to the same invisible family — undetectable in the spreadsheet, decisive in the import. Small trials catch invisible faults while they remain small.

Let a second pair of eyes do the reading. The file's maker reads intentions into it and glides over the shifted column, seeing what was meant rather than what is there. A colleague with no stake in the file spots the shift at once. No heavy approval chain is required — one other person, one pass over the differences, before the button. That single pass shrinks bulk updating's blast radius below hand editing's, for the simple reason that hand editing gets no second reader at all.

Print the differences when batches run large. Paper slows eyes usefully; red pens mark what screens let slide. Shops printing diffs for big revisions look old-fashioned right up until the first shifted column gets caught at the table instead of on the storefront.

## Keep the units small and the files findable

Resist updating everything in one file. Split by product group. Split by kind of change: prices in one batch, descriptions in another, display settings in a third. When something looks wrong afterward, small units tell you which batch to roll back. A mixed mega-file leaves you guessing which change caused damage and rolling back good changes alongside bad — teaching staff that bulk updating is indeed dangerous, a lesson the file design earned, not the method.

Give files one home. A single folder, naming habits carrying dates, before-and-after pairs kept together like facing pages. Anyone opening that folder should answer two questions: what is live now, and which file put it there? Update files scattered across personal desktops and chat attachments make the search for the current version outlast the update itself. Shops revising products weekly feel this first: work quietly becomes archaeology, digging through layers of "final" to find the present.

Treat the folder as the catalogue's memory. Hand editing forgets; folders remember. Months later, a customer asks why a description changed in spring, and the folder answers with a date and a name while memory shrugs. That answerability outweighs minutes saved, because it lets a shop change its catalogue often without fear.

Decide, too, whose hand may apply an update. Preparing a file and applying it are different powers, and small shops blur them at their peril. Let anyone prepare; let two named people apply, after the second-reader pass. The restriction is not distrust — it is what keeps the record meaningful. A folder where anyone can apply anything records everything and guarantees nothing. Two names on the applying side form the human half of undo design: when something looks wrong at 9 a.m., everyone knows whose file went in last night and where its predecessor sits.

## A worked example: the spring price revision

Walk one revision through the designed way. The shop holds 180 products; spring prices rise on 60. Monday: the current catalogue is saved as products_20260302_before.csv, the folder noting the reason — spring revision, prices only. The working file changes exactly 60 price cells, nothing else, because the batch is prices-only by rule. Five products go first as trial: one bestseller, one slow mover, one with a long name, one carrying a special character in its title, one newly added. Their storefront pages get inspected letter by letter. Long name survives. Special character survives. Trial passes.

Then the difference view: 60 rows differ, each in the price column only. The second reader — the staffer who runs the register, not the file's maker — reads those 60 lines against the printed price list, red pen moving, and catches one transposed digit: 1,980 where 1,890 belonged. One line fixed, file re-saved as products_20260302_after.csv, applied. Total elapsed: an afternoon, catch included. The hand-editing version of the same job, by the shop's own memory, took three evenings the previous spring and produced two wrong prices customers reported.

Notice where design earned its keep. Not in applying, which took seconds either way. In the trial proving the encoding. In the difference view isolating 60 lines from 180. In the second reader whose pen caught what the maker could not see. Speed was real but incidental; the catch was the product.

## The archive shelf: last season's files

Keep old seasons' file pairs rather than overwriting them into oblivion. The archive shelf — last spring's before-and-after, the autumn revision, the year-end sale set — looks like clutter until a customer disputes a price from three months ago, or a staffer asks what a description used to say before its rewrite. Then the shelf answers in seconds what memory cannot answer at all.

Archive with the same naming discipline and a yearly tidy: one folder per year, pairs intact, one-line reasons still attached. Storage is cheap; reconstruction is not. A shop able to produce any past state of its catalogue on demand has quietly acquired a superpower hand-editing competitors lack: it can change its mind about the past, because the past is filed rather than overwritten.

## Speed follows the record, not the other way round

Stopping one-by-one editing is not mainly about finishing sooner. It is about working in a form where changes can be reviewed before they land, reversed after they land, and explained long after. Save originals with dates in their names. Read differences with a second reader and a red pen. Trial on a few products, widen in small units, keep files in one findable home.

What bulk updating really buys, underneath the speed, is a paper trail. Because before and after survive as files, mistakes can be undone; because they can be undone, trials become possible; because trials are possible, the table gradually takes over work hands used to fear. Check the CSV side of the official pages (https://l-hub.info/), then make one rule for the next update: the pre-update file gets saved and dated before anything else happens. That single habit is where designed CSV operations begin — and where the fingertip finally stops whispering.
