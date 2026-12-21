# Prototype the online prop hold request

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Web and Digital Interface Designers](../README.md) › everyday assignment for O\*NET task 21691

> **O\*NET task:** Create Web models or prototypes that include physical, interface, logical, or data models.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build a clickable grayscale wireframe of a prop rental house's online hold request, plus a short PDF showing the screen flow and data model for the developer. |
|:---|:---|
| Employer (invented) | Halloran & Wick Prop Rentals, New York, NY |
| To hand over | Clickable HTML wireframe prototype and a one- to two-page PDF of the screen map and data model |
| Time a person needs from scratch | **27 hours** (three estimates: 26, 27, 28) |
| Left for a person after the AI | **20 minutes**, so 98.8% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 15 minutes, 20 minutes, 20 minutes) |
| Mistakes that matter | **1**, and 1 harmless slip |
| The AI worked for | 15 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Wanda Walker <wanda@halloranwick.com>  
> **To:** Yuki Woods <yuki@halloranwick.com>  
> **Date:** Tuesday, September 15, 2026, 10:06 AM  
> **Subject:** Hold request prototype for the 22nd
>
> Hey Yuki,
>
> So we're finally killing the PDF form and letting people ask for holds from the website. Before Piotr builds anything, I want four of our regulars to have a go at it on Tuesday the 22nd and see where they get stuck.
>
> Could you make us a clickable wireframe of the whole thing? Browse the catalog, set dates, build a pull list, fill in the form, send it, see the "we got it" page. Ebony's three task cards are in the session plan, and each one has to work start to finish with the real items, the right availability and the right money. These folks know our prices and they'll notice. Anything off those paths can be a dead end, as long as it says so.
>
> Keep it gray and boxy. No colors, no photos, empty boxes for pictures are fine. I don't want to spend the day talking about fonts. It does need to work on both a phone and a laptop, and Ebony needs an easy way to start it over between tasks.
>
> Two things I need from you by end of day Friday:
>
> 1. The prototype, as one HTML file I can just double-click. The wifi in the back room is hopeless, so it can't need the internet.
> 2. A PDF for Piotr, a page or two: how the screens connect, and the data model for a request.
>
> Everything's attached: Vikram's Stockroom export, our rental terms, the old form, notes from Thursday's meeting (you were out), and the session plan.
>
> Shout if you want coffee, I'm doing a run at 11.
>
> Wanda

Files that came with it ([all of them as text](inputs-as-text.md)):

- [meeting\_notes\_2026-09-10.docx](inputs/meeting_notes_2026-09-10.docx) · Word document, 38 KB
- [pull\_request\_form\_current.pdf](inputs/pull_request_form_current.pdf) · PDF, 4 KB
- [rental\_terms\_2026.docx](inputs/rental_terms_2026.docx) · Word document, 38 KB
- [session\_plan\_2026-09-22.docx](inputs/session_plan_2026-09-22.docx) · Word document, 38 KB
- [stockroom\_export\_2026-09-14.xlsx](inputs/stockroom_export_2026-09-14.xlsx) · Excel workbook, 17 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [hold\_request\_prototype.html](output/hold_request_prototype.html) · web page, 73 KB
- [screens\_and\_data\_model.pdf](output/screens_and_data_model.pdf) · PDF, 49 KB

hold\_request\_prototype.html:

<a href="preview/1.webp"><img src="preview/1.webp" alt="hold_request_prototype.html, page 1" width="300"></a>

screens\_and\_data\_model.pdf:

<a href="preview/2.webp"><img src="preview/2.webp" alt="screens_and_data_model.pdf, page 1" width="420"></a> <a href="preview/3.webp"><img src="preview/3.webp" alt="screens_and_data_model.pdf, page 2" width="420"></a>

Covering note. The graders had it too.

> Wanda, the prototype and Piotr's PDF are ready. I ran all three task cards start to finish in Chrome at laptop size, zoomed to 200%, and at 412 px phone width. I also did card 2 using only the keyboard. I haven't tried it on your actual Pixel, so Ebony should run one card on it when she copies the file over.
>
> **What each card should end on, for Ebony**
>
> | Card | Holds | Rental | Delivery | Estimate | Replacement value |
> |---|---|---|---|---|---|
> | 1. Newsroom, 2 weeks | All first hold | \$783.00 | \$450.00 | **\$1,233.00** | \$3,300, COI needed |
> | 2. Hotel lobby, 1 week | Chairs second hold, rest first | \$535.00 | \$350.00 | **\$885.00** | \$3,840, COI needed |
> | 3. Student short, 3 weeks | All first hold | \$190.00 | Pickup | **\$190.00** | \$760, COI or card |
>
> - **Card 3:** only 4 of the 5 cafe chairs are free. Before the dates change, the rental comes to \$142.50, so the \$150 minimum kicks in. After the change, everything still works.
> - **Starting over:** the "Start over" button is at the top of every screen. It clears everything and goes back to W-1001.
>
> **Good to know before the 22nd**
> - Attaching a COI adds a stand-in file, so nobody needs a real one.
> - Rental Terms, Visit, About and the phone number are dead ends, and they say so.
> - Everything I drew is gray, but the pop-up calendar and menus are Chrome's own and may show some color.
> - I left client and show names out of the file completely. The neon OPEN sign is hidden, and the replica guns say to call.
> - I added one thing from the Rental Terms: a "We'll bring it back ourselves" box that charges delivery one way.
>
> **Questions**
> 1. Can Vikram check the item notes? I reworded his counter notes for clients, such as "Squeaks. Let your sound department know."
> 2. Should we count bookings day by day? Thursday's rule adds up every booking that touches the dates, even ones that don't overlap each other. That can tell people we have fewer than we do. The prototype follows the rule as written, and none of the cards are affected. The example is in Piotr's PDF, with three smaller points to settle before he builds.
>
> Files are in output/:
> - hold_request_prototype.html
> - screens_and_data_model.pdf

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 20 minutes | 1 | 1 |
| Without it | nothing | 0 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All three test tasks run start to finish offline, at laptop and phone sizes, with the right items, availability and prices. Piotr's two pages cover what he asked for. The two search quirks don't block any task.
- **Nothing** (counts). All three test tasks run start to finish offline, at laptop and phone sizes, with correct stock counts, holds and prices. The two search quirks don't block any task, and the developer's PDF is complete.
- **Nothing**. All three test tasks run from start to finish on laptop and phone sizes, offline, with correct items, availability and prices. The two search quirks don't block any task, and the developer's PDF is complete.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. Searching the catalog for "benches" says nothing matches, although the shop has two kinds of bench. It should find the church pew and the waiting room bench, as "bench" does. No task needs a bench, and the Type filter still finds them. *(does not work)*
2. Searching "phone" lists all 14 items in the Office & Phones category, including typewriters and a file cabinet, because the search also matches the category name. It should list only the telephones and their ring box, as "telephone" does. *(does not work)*

The verdict: All three tasks run start to finish on phone and laptop, offline, with correct prices, availability and hold types, and the developer's PDF is complete and clear. The only faults are small search slips, such as \"benches\" finding nothing, and none blocks a task.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Items, availability, hold types and prices came out right on all three task cards, and the layout held up at phone, laptop and zoomed sizes. | All three task cards run start to finish on phone and laptop, with correct availability, second holds and prices calculated live. | All three task cards run start to finish on phone and laptop with the right items, availability, hold type and money. |
| What holds it back | Catalog search stumbles on a few ordinary words: "benches" finds nothing and "phone" brings up typewriters and a file cabinet. | Catalog search has small quirks: "benches" finds nothing and "phone" returns the whole office category. | Catalog search has small quirks: "benches" finds nothing and "phone" also brings up typewriters and a file cabinet. |
| Why this grade | Wanda can run her sessions with it as it stands. The stock and price rules really work, second holds are obvious, starting over is easy, and the developer's two pages flag real problems to settle. Only small search quirks remain. | I ran every task at three screen sizes; items, stock and totals were all right. It works offline, resets easily, and the two-page developer PDF is complete and raises real open questions. Only trivial search quirks remain. | I ran every task at phone, laptop and zoomed sizes; all finished with correct prices and stock. The developer's two pages are precise and raise real open questions. Only harmless search quirks remain, so it beats most professionals' work. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. All three task cards run start to finish at phone and laptop size, with correct stock, holds and prices. The search quirks are small, the chosen category shows clearly, and one click clears it. Piotr's PDF is complete.
- **Nothing** (the middle answer). All three task cards run start to finish at phone and laptop sizes with correct items, availability and prices. The search quirks are easy to recover from: the chosen category stays highlighted and a clear link sits beside the results.
- **Nothing**. The task cards reach the right availability and prices, and it runs offline at phone and laptop widths. The search quirks are minor: the chosen category is clearly highlighted, a clear link sits beside it, and telephones list first.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **15 minutes**. Make an item-number search look through the whole catalog whatever filters are on, have the "Nothing matches" message name any active category, then retest searches on phone and laptop.
- **20 minutes** (counts). Make a typed item number search the whole catalog whatever filters are on, have the no-results message name any active filter, then retest on phone and laptop.
- **20 minutes**. Make an item number search look through the whole catalog whatever filters are on, have the "Nothing matches" message name any active filter, then retest on phone and laptop.

### Confirmed mistakes

Mistakes that matter:

1. Search looks only inside the category still selected. With Seating on, typing the lamp's number, LT-2210, says "Nothing matches" though it is in stock. An item number should find the item anywhere, or the message should name the category limit. *(does not work)*

Slips that would do no harm:

1. Searching "phone" lists all 14 items in the Office & Phones category, including typewriters, a file cabinet and a desk tray, because category names are searched too. It should list the six telephone items. *(does not work)*

The verdict: All three task cards run start to finish with the right availability, holds and prices, and the developer's PDF is sound. The main flaw is search: it stays limited to the chosen category without saying so, so testers may be told stocked items don't exist.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | All three task cards run start to finish with the real items, correct availability, second holds and prices, on both phone and laptop. | All three task cards can be completed with real stock, correct holds and correct prices, on phone and laptop, from one offline file. | All three task cards can be completed with real items, correct availability and correct money, on phone and laptop, with second holds plainly explained. |
| What holds it back | Search stays inside the chosen category, so a tester typing a valid item number can wrongly be told nothing matches. | Search stays inside the selected category, so a valid item number can come back as "Nothing matches" and mislead a tester. | Searching an item number while another category is selected wrongly says nothing matches, which could mislead a tester mid-session. |
| Why this grade | I ran all three tasks and every total matched the shop's own rules. The developer's PDF is complete and raises real problems early. The search flaw may trip a tester, but a visible link clears it. | Dates, availability, second holds and money all work as the shop's rules say, and the developer's PDF is precise and raises real issues. The search flaw may trip a tester but is easily cleared and fixed. | The prototype is ready for the test day: prices, availability and date changes check out, and the developer's PDF is precise. The search flaw is real but easy to recover from. Most designers would deliver less working logic. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Compared all 63 items and 46 bookings in the HTML with the Stockroom export: every figure matches. Only two era labels are reworded, and the neon sign is correctly left out
- Worked out cards 1 to 3 by hand: \$1,233.00, \$885.00 and \$190.00, with replacement values of \$3,300, \$3,840 and \$760. The prototype and the message both match
- Ran all three cards start to finish in Chrome at 1366x768, 683x330 (200% zoom) and 412 px wide: all complete, with no script errors and no sideways scrolling
- Ran the card 2 flow by keyboard only (with the chairs as the one item): it reached the W-1001 page with focus visible throughout
- Card 3 date change: the list is rechecked, all lines still work, and the estimate goes from the \$150 minimum to \$190
- Forced a quantity over the limit and dates that clash with a confirmed booking: both lines are flagged, not dropped, and block the next step
- Weekend dates are refused, with the nearest open days offered. Start over clears everything and returns to W-1001
- No internet links and no client or show names in the HTML file
- PDF: the free-count rule, money rule, SE-1042 example (3 against 6) and field list agree with the meeting notes and the export. Both pages are readable
- Searched with the wording on the task cards from the full catalog: the right item comes up for each one tried
- Searched with a category still selected: items in other categories are reported as not existing

Inspector 2:

- Compared all the prototype's embedded items and 46 bookings with the Stockroom export: rates, quantities, sizes, replacement values, status and dates all match. Only the Web = N neon sign is left out, and no client or production names appear in the file.
- Worked out the three cards independently: \$783 + \$450 = \$1,233; \$535 + \$350 = \$885; \$190 (and \$142.50 raised to \$150 before the date change). Replacement values are \$3,300, \$3,840 and \$760. The prototype and message agree.
- Ran all three cards start to finish in Chrome at laptop, 200% zoom and 412 px phone sizes: right totals and hold types, no script errors, no sideways overflow.
- Checked the first/second/no hold rule against my own code for 400 random date ranges, every item and 8 quantities each: no differences.
- Ran card 2 by keyboard only at 200% zoom: completed, and every control I tabbed to was fully on screen.
- Tested dates: two-day notice, weekends, Thanksgiving, same-day, and the one-week/two-week boundary all behave as the Rental Terms say.
- Changed dates with items on the list: lines that no longer work are flagged and kept, and block going on to the details screen.
- Tried about 35 searches in the cards' wording and by item number: the right items come up for every card.
- Tested form errors, zone C by quote, one-way delivery, the \$2,500 COI switch, phone-only items, dead ends, reload and Start over: all work as described.
- Read both PDF pages: diagram, rules, SE-1042 example (3 by the rule, 6 day by day), fields, types, required flags and statuses agree with the meeting notes and the prototype. Nothing overlaps or is cut off.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Card 1 (newsroom, Oct 1 to 15): 14 days = 2 weeks, so 1.5 x week rate. SE-1042 x6 \$315, TB-4004 x2 \$285, LT-2210 x2 \$75, OF-3107 x4 \$108 = rental \$783.00. Brooklyn is Zone B, \$225 x 2 = \$450. Estimate \$1,233.00 before tax.
   - The work **agrees**
2. Card 1 availability: all four lines are first holds. Free: SE-1042 7 of 10 (3 out to Oct 9), TB-4004 3 of 4, LT-2210 5 of 6 (1 in shop), OF-3107 8 of 14 (1 in shop, 5 confirmed). Replacement value \$3,300, so a COI is required and card is not offered.
   - The work **agrees**
3. Card 2 (hotel lobby, Oct 5 to 9): 1 week. SE-1118 x2 \$330, LT-2231 x2 \$120, TB-4031 x1 \$85 = rental \$535.00. West 45th Street is Zone A, \$175 x 2 = \$350. Estimate \$885.00 before tax. Replacement value \$3,840, so a COI is required.
   - The work **agrees**
4. Card 2 holds: SE-1118 goes in as a second hold (both chairs on first hold B26-0912, Oct 2 to 16, with no second hold yet). LT-2231 (3 of 3 free) and TB-4031 (due back Oct 2, so free Oct 5) are first holds. The other client and show are never displayed.
   - The work **agrees**
5. Card 3 (student short, Oct 16 to 27): only 4 of 12 SE-1060 are free because 8 are confirmed Oct 14 to 30, and no second hold is possible on those. With OF-3121 x1 and LT-2218 x1 the week total is \$95; 11 days = 2 weeks = \$142.50, billed at the \$150 minimum.
   - The work **agrees**
6. Card 3 after the return moves to Nov 3: 18 days = 3 weeks, so 2.0 x \$95 = \$190.00 and the minimum no longer applies. All lines recheck as first holds. Pickup is free. Replacement value \$760, so a card authorization for \$760 is allowed; no card number is collected online.
   - The work **agrees**
7. Data model: a Request header with many Request Lines. Each line refers to a read-only Stockroom item, keeps a copy of week rate and replacement value at sending, carries first/second hold type and its own accept/decline status, and has a Stockroom booking number filled in after acceptance. Fax, billing, camera dates, PO and signature are dropped.
   - The work **agrees**
8. Catalog display: LT-2262 (Web = N) is hidden; AR-5040 and AR-5041 (Web = CALL) are shown with a phone-us message and cannot be added to a request.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
