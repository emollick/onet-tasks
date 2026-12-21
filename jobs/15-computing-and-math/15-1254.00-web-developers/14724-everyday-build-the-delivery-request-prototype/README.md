# Build the delivery request prototype

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Web Developers](../README.md) › everyday assignment for O\*NET task 14724

> **O\*NET task:** Create Web models or prototypes that include physical, interface, logical, or data models.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build a clickable phone prototype of a landscape supplier's online delivery request, with real materials, delivery rules and prices, plus the ticket dispatch would receive. |
|:---|:---|
| Employer (invented) | Elden Cinder & Stone Supply, Flagstaff, AZ |
| To hand over | Clickable prototype in one self-contained HTML file |
| Time a person needs from scratch | **22 hours** (three estimates: 20, 22, 22) |
| Left for a person after the AI | **30 minutes**, so 97.7% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 25 minutes, 30 minutes, 30 minutes) |
| Mistakes that matter | **1**, and 1 harmless slip |
| The AI worked for | 14 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **MEMO**
>
> **To:** Kwame Parker, Web Developer  
> **From:** Christina Hansen, Director of Customer Service, Elden Cinder & Stone Supply  
> **Date:** Friday, May 15, 2026  
> **Re:** Clickable prototype for online delivery requests
>
> Kwame,
>
> We missed you on Tuesday! The workshop went better than I dared hope, and everyone left agreeing on what the online delivery request should look like. Now I'd love for you to bring it to life.
>
> Please build a clickable prototype that a customer can go through on a phone, from typing in a ZIP code to seeing "your request is in," plus the ticket as it would reach Otis's desk. On Thursday the 21st Natalie will put it in front of five customers, and Otis and Homer will look at the ticket side on the laptop. What we learn decides whether we build the real thing this summer.
>
> It should use our real materials, prices and delivery rules, and the numbers need to be right. Our customers will know if they aren't, and so will Otis. Natalie's task cards show what people will be trying first, but they'll be free to wander after that.
>
> Here's what I've attached:
>
> - Natalie's workshop notes, with the wording we agreed on
> - her drawing of the screens
> - the 2026 bulk price list
> - Otis's zones and trucks workbook
> - the paper delivery ticket, one filled in and one blank
> - Priya's web brand sheet and the logo
> - the session task cards
>
> Please send back one HTML file, `delivery_request_prototype.html`, with everything inside it so Natalie can copy it to the phones and tap it open. Nothing needs to be sent or saved anywhere, and it doesn't have to be code we'd keep.
>
> Noon on Wednesday the 20th would give Natalie time for a practice run.
>
> Thank you, Kwame. I can't wait to see it!
>
> Christina

Files that came with it ([all of them as text](inputs-as-text.md)):

- [brand\_sheet\_web.pdf](inputs/brand_sheet_web.pdf) · PDF, 61 KB
- [bulk\_price\_list\_2026.csv](inputs/bulk_price_list_2026.csv) · CSV table, 3 KB
- [dispatch\_zones\_and\_trucks.xlsx](inputs/dispatch_zones_and_trucks.xlsx) · Excel workbook, 10 KB
- [elden\_logo.svg](inputs/elden_logo.svg) · drawing (SVG), 11 KB
- [paper\_delivery\_ticket.pdf](inputs/paper_delivery_ticket.pdf) · PDF, 80 KB
- [session\_task\_cards.docx](inputs/session_task_cards.docx) · Word document, 36 KB
- [workshop\_notes\_2026-05-12.docx](inputs/workshop_notes_2026-05-12.docx) · Word document, 39 KB
- [workshop\_sketch.png](inputs/workshop_sketch.png) · picture, 287 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [delivery\_request\_prototype.html](output/delivery_request_prototype.html) · web page, 55 KB

delivery\_request\_prototype.html:

<a href="preview/1.webp"><img src="preview/1.webp" alt="delivery_request_prototype.html, page 1" width="420"></a>

Covering note. The graders had it too.

> Christina,
>
> The prototype is ready: one file, `delivery_request_prototype.html`. It runs from the ZIP code to "your request is in," and then to Otis's ticket. It works with no connection, and its date stays at Thursday, May 21, 9:00 am.
>
> I checked the prices, loads and yardage against a separate calculation covering every material we can book, and they matched. I also ran all five task cards in Chrome at phone size, but I haven't had it on an actual Samsung.
>
> **What each card should show**
>
> | Card | Result | Total before tax |
> |---|---|---|
> | 1. Driveway in town | 5.5 yards, 1 load, first day Fri, May 22 | \$262.00 |
> | 2. Doney Park contractor | 22.5 yards, 3 loads; on Tue, May 26 only the afternoon is open | \$1,338.75 (regular price \$1,485.00 until the account number goes in) |
> | 3. Munds Park cabin | 3 yards is under the minimum, so it offers 4; ticket says CALL FIRST | \$341.00 |
> | 4. Sedona patio | 12 yards, small truck, 3 loads, Wednesdays only | \$1,368.00 |
> | 5. Page | "We don't deliver to 86040 yet" | none |
>
> **For Natalie's practice run**
> - Open the file with Chrome. Samsung phones may offer another viewer first.
> - Turn off Chrome's address autofill on both phones. The file asks Chrome not to suggest earlier answers, but Chrome can ignore that.
> - Start over is on every screen, because the Page customer never reaches Sent. It also resets the number to W-10001.
> - The ticket appears only on the device that sent the request. For Otis and Homer, fill one in on the laptop.
> - The phone numbers are live links to our real lines. Tapping one opens the dialer.
>
> **Choices I made that the notes didn't cover**
> - The dump spot is required.
> - "Order another load" keeps the dump spot and PO number along with the site and details.
> - If someone carries on with an account number we don't know, the ticket shows it marked "(not found)" at the regular price.
>
> **Questions for Otis**
> 1. Have any more days filled up? I used his list as of May 13.
> 2. Should his ZIP notes, like "check in at the campus receiving desk first," go on the ticket? The paper form has no box for them, so I left them off.
>
> Kwame

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 30 minutes | 1 | 1 |
| Without it | 36 minutes | 2 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. All five customer tasks run correctly, with the right amounts, prices, trucks, days and wording, and the ticket matches the paper form. The two faults need unusual detours, and the customer can still see the figures used.
- **Nothing** (the middle answer). All five task cards run correctly, with the right prices, loads, days, wording and dispatch ticket. The two faults appear only when customers change earlier answers; the phone's own Back button works and the depth used is shown.
- **Nothing**. All five task cards gave the right yards, loads, prices, days and messages, and the tickets checked were correct. The two faults appear only in unusual detours, show plainly on screen, and wouldn't spoil a supervised tryout.

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **26 minutes**
  - Change the Back button's rule so that, when the final check screen is blocked by a new problem, it returns to the answer just changed, then test each such route. (20 minutes)
  - Make choosing a different material always reset the depth to that material's usual figure, even if the customer typed one earlier, and check the yards and price follow. (6 minutes)
- **36 minutes** (counts)
  - Make the page remember which answer the customer changed, send Back there when a later step has a problem, and test it with the phone's own Back button. (30 minutes)
  - Make choosing a different material always reset the depth to that material's usual figure, even if a depth was typed earlier, then check the sand example gives 1.5 yards. (6 minutes)
- **38 minutes**
  - Make the Back button remember which answer the customer changed and return there when a later step is blocked, then test it with too many loads and a lost day. (30 minutes)
  - Reset the depth to the new material's usual figure whenever the material changes, even if a depth was typed, then check the yards and price follow. (8 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. If a change made from the final check screen causes a problem at a later step, such as too many loads or a lost delivery day, the on-screen Back button just redraws the same screen. It should return customers to the answer they changed. *(does not work)*
2. Once a customer has typed a depth, switching material keeps it, while the note says depth starts at the new material's usual figure. Sand stayed at 4 inches, not 1, giving 5.5 yards instead of 1.5. It should reset to the usual depth. *(does not work)*

The verdict: The prototype runs from ZIP code to dispatch ticket, and its prices, loads, days and agreed messages are right for all five task cards. Its faults appear when customers change answers: Back can get stuck, and an old depth can carry over to a new material.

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
| What it does best | Every task card runs to the right truck, loads, days and price, and the dispatch ticket mirrors the paper form box for box. | All five task cards run correctly from ZIP to dispatch ticket, with the right prices, trucks, loads, delivery days and agreed wording. | All five task cards run correctly, with the right yards, trucks, loads, prices and days, and a ticket that matches the paper form. |
| What holds it back | Changing answers late can trip people: a typed depth carries over to a new material, and Back can redraw the same screen. | After a change from the final check causes a later problem, the on-screen Back button goes nowhere, and a typed depth carries over to new materials. | Changing answers late can trip people up: Back sticks on one screen, and a typed depth carries over to a new material. |
| Why this grade | I ran the task cards and the prices, loads, dates and messages came out right, on clear phone screens with a faithful ticket. The two faults only appear when someone changes earlier answers, and they would not stop Thursday's sessions. | It is ready for Thursday's sessions: one offline file, correct numbers, big clear buttons and a ticket matching the paper form. The two faults appear only when people backtrack, and most developers would leave more behind. | Every planned customer task works with correct numbers, the agreed wording and a faithful dispatch ticket, in one offline file. The two faults appear only when people go back and change answers, and neither stops the sessions. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. All five task cards run correctly, with the right prices, loads, days and tickets. The two known faults appear only when someone backtracks, and the final screen still shows the true order. That is fine for a throwaway test version.
- **Nothing** (the middle answer). Prices, loads, days and ticket follow the yard's rules, and the customer cards I checked give the right totals. The two known slips are off the main path and show on screen, so Thursday's sessions can run.
- **Nothing**. All five task cards run correctly, with right prices, loads, days and tickets. The two faults appear only when someone backtracks, and the check screen still shows the true order and price, so the customer sessions can go ahead.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **25 minutes**. Keep a copy of the request when Change is tapped, restore it on either Back button (screen or phone) unless saved, then retest each section, including linked material-and-amount changes.
- **30 minutes** (counts). Remember the request when Change is tapped, restore it if the customer leaves by either Back button without saving, and test every section, including changes that run across two screens.
- **30 minutes**. Remember the request when Change is tapped, restore it on Back (on-screen or phone button) unless saved, then retest every section, including changes that run across two screens.

### Confirmed mistakes

Mistakes that matter:

1. When changing an answer from the final check screen, the button says "Save change", but tapping Back without saving keeps the edit anyway. The order and price change without notice. Back should leave the request as it was. *(does not work)*

Slips that would do no harm:

1. If a customer has typed a depth and then switches material, the old depth stays, while the line below says it starts at the new material's usual. Sand opens at 3 inches beside "Depth starts at 1 inch". *(does not work)*

The verdict: The prototype runs offline from ZIP code to dispatch ticket, and its prices, loads, delivery days and wording match the company's files on all five task cards. Its main fault is that backing out of a change on the final check screen still alters the order.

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
| What it does best | Prices, loads, delivery days and the dispatch ticket follow the company's real rules correctly on every task card, in one offline file. | Prices, truck loads, delivery days and the dispatch ticket follow the company's real rules correctly, from ZIP code to sent request. | Prices, truck loads, delivery days and the dispatch ticket follow the company's real rules, and the agreed wording appears where it should. |
| What holds it back | When changing an answer from the final check screen, tapping Back without saving still keeps the edit, so order and price can shift unnoticed. | Tapping Back while changing an answer from the final check screen keeps the unsaved edit, so order and price can shift unnoticed. | Tapping Back while changing an answer from the final check screen keeps the unsaved edit, quietly altering the order and price. |
| Why this grade | All five customer scenarios work with correct prices, agreed wording and a faithful ticket, and the cover note helps run the session. The Back button flaw is real but off the main path and visible before sending. | It is ready for Thursday's sessions: every task card gives the right result, the screens suit phones, and the ticket matches the paper form. The Back button fault is real but unlikely to spoil the test. | The whole journey works on a phone with correct prices, delivery rules and a faithful ticket. The message prepares Natalie well. The Back flaw is real, but the check screen still shows the changed total before sending. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- All 19 bookable or out-for-now materials compared field by field with the price list CSV: no differences. Seasonal, discontinued and non-bulk items are left off, and Rose DG is grayed with mid-June.
- Independent recalculation of 27,360 combinations (material, zone, small-truck-only, account, 0.5 to 45 yards) for truck, loads, material \$, delivery \$, tons, minimum and over-three-loads: 0 mismatches.
- All ZIPs in the workbook resolve to the right zone or PO box message. 86004 asks the two-zone question and 86040 is refused with the agreed wording.
- Cards 1 to 4 run end to end offline at 360 and 412 px: \$262.00, \$1,485.00 then \$1,338.75, \$341.00, \$1,368.00, all as the message says. Card 5 stops at the ZIP.
- Day lists for zones 1 to 4: next six running days are right, May 23 is FULL, May 25 is skipped, and May 26 morning is full with the afternoon open.
- Dispatch ticket compared with form D-12: same boxes in the same order, WEB, 5/21/26, the W- number, S/T, acct tag, CALL FIRST highlighted, driver section blank.
- Changed site, ZIP, material and account from the Check screen using Save change: truck, loads, price and days followed correctly.
- Order another load keeps the site and details. Start over leaves no values behind, even after the phone's Back button.
- Layout at 360 and 412 px: no sideways scroll, no visible button or field under 48 px, no script errors, no network requests.
- Opened a Change screen from Check and send, picked something else and tapped Back instead of Save change: the edit was applied anyway.

Inspector 2:

- All 5 task cards run in Chrome at 360 px, offline: yards, loads, days, totals and ticket match my own figures and the message's table (\$262.00, \$1,338.75, \$341.00, \$1,368.00, Page refused)
- 30,400 combinations of material, zone, site and account compared with an independent calculation of truck, loads, total, tons, minimum and over-three-loads: 0 differences
- Work-it-out yardage for all 19 materials over many sizes compared with exact fractions: 0 differences
- Embedded price list compared with the CSV: all 19 shown items match; seasonal, discontinued and non-bulk items left off; Rose granite grayed with mid-June
- Delivery days for zones 1 to 4: Memorial Day skipped, Sat May 23 full, Tue May 26 afternoon only, all correct
- Agreed wording for unserved ZIP, PO box ZIP, minimum, big job, small truck, bad account and Sent: matches the notes
- Ticket boxes and their order compared with form D-12: match; CALL FIRST, S/T code, yard names and blank driver section correct
- Order another load, Start over and the phone's Back after sending: details kept or cleared correctly, number goes to W-10002 then resets
- Changing ZIP or material from Check with Save change: truck, loads, price and days follow correctly
- Leaving a Change screen with Back instead of Save change: the edit is kept anyway
- Typing a depth, then switching material: the old depth stays
- Page images at phone and laptop width: no overflow, overlap or unreadable text

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Card 1 (86001, 3/4 in red cinders, 42 x 12 ft x 3 in): 4.67 yd + 10% settle = 5.13, rounds up to 5.5 yd; zone 1; one small-truck load; material \$187.00 (5.5 x \$34) + delivery \$75.00 = \$262.00; 4.7 tons. Earliest open day is Fri, May 22.
   - The work **agrees**
2. Card 2 (86004 Doney Park, zone 2, ABC road base, 62 x 24 ft x 4 in, account EC-1047): 18.37 yd + 20% = 22.04, rounds up to 22.5 yd; tandem carries 10 yd (15 / 1.45 = 10.34, rounded down), so 3 tandem loads; \$888.75 (22.5 x \$39.50) + \$450.00 = \$1,338.75; 32.6 tons. At the regular price, before the account number is entered: \$1,035.00 + \$450.00 = \$1,485.00. On Tue, May 26 only the afternoon is open.
   - The work **agrees**
3. Card 3 (86017 Munds Park, zone 3, shredded pine bark): 3 yd is under the 4 yd minimum, so the minimum message and button appear; at 4 yd one small-truck load, \$176.00 + \$165.00 = \$341.00; 1.4 tons. Ticket shows small truck only = Yes (way in under 10 ft), CALL FIRST = Yes (not sure about branches), gate code 4471. Days: May 26, May 28, Jun 2, 4, 9, 11.
   - The work **agrees**
4. Card 4 (86336 Sedona, zone 4, tan decomposed granite, 12 yd): steep drive means small truck only, which carries 5 yd of this material (7 / 1.35 = 5.19), so 3 loads and the small-truck message; \$648.00 + 3 x \$240 = \$720.00, total \$1,368.00; 16.2 tons. Days are Wednesdays only: May 27, Jun 3, 10, 17, 24, Jul 1, with one 8-3 window.
   - The work **agrees**
5. Card 5 (86040 Page): ZIP is not on the list, so the out-of-area message shows and the request stops at step 1. 86002, 86003 and 86339 give the PO box message instead.
   - The work **agrees**
6. Material list: 18 items can be picked, plus Decomposed Granite, Rose shown grayed as back mid-June. Left off: 1 seasonal, 2 discontinued and 3 with no bulk delivery (25 rows in the price list).
   - The work **agrees**
7. Days with the date fixed at Thu, May 21, 2026, 9:00 am: zone 1 shows May 22, 23 (full), 26, 27, 28, 29; zone 2 shows May 22, 26, 27, 28, 29, Jun 1. Mon, May 25 is closed, and the morning of May 26 is full in every zone that runs that day.
   - The work **agrees**
8. Four or more loads stops with the contractor desk message and no price. For example 35 yd of ABC road base on the tandem (10 yd a load) needs 4 loads.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
