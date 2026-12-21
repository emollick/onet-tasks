# Test the new store before Friday's launch

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Web Developers](../README.md) › demanding assignment for O\*NET task 14710

> **O\*NET task:** Perform Web site tests according to planned schedules, or after any Web site or product revision.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Test a parts store's new site before launch, replay 167 real orders through it, and hand back launch-ready settings, a findings workbook and a one-page go or no-go note. |
|:---|:---|
| Employer (invented) | Hueco Cooler Supply, El Paso, TX |
| To hand over | Edited settings.js and catalog.js, an Excel workbook and a one-page Word note |
| Time a person needs from scratch | **16 hours** (three estimates: 14, 16, 16) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 19 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Amanda Greene <amanda@huecocoolersupply.com>  
> **To:** Joseph Hall <joseph@huecocoolersupply.com>  
> **Cc:** Curtis Park <curtis@huecocoolersupply.com>  
> **Date:** Tuesday, June 23, 2026, 7:52 AM  
> **Subject:** Testing the new site before Friday
>
> Morning Joseph!
>
> Ok so the new web site is supposed to take over at 6 am this Friday, the 26th, and I need you to test it properly before it does. It's 103 today, the phones are nuts, and this is the one week of the year I can't have the site doing something dumb.
>
> Dylan's new version is in the site folder with his notes. He's on a river until July 1, so nobody can change the program itself before then. What we can change is settings.js and catalog.js. Curtis copies those two up Friday morning and that's the launch.
>
> I've put in Curtis's counter sheet and price book, the letter we sent the trade accounts, and last week's emails about who wants what. Oh, and the web orders from the old site, June 8 to 21. Please run every one of those through the new site as if it came in after the change. They're real orders, so if the new site is going to trip on something I'd like it to be one of those and not a customer.
>
> What I need back by end of day Thursday:
>
> 1. settings.js and catalog.js, exactly as Curtis should put them up Friday.
> 2. An Excel workbook. What you found wrong, how to make it happen again so Dylan can see it, and what we're doing about it for now. Then all the orders, one row each, with what the new site would charge using your settings and what it should charge.
> 3. A one page note to me in Word. Do we go Friday or not, what's on and what's off, and what's still going to be wrong if we do. Dana and Curtis will read it too, so plain English please. If somebody isn't getting what they asked for, tell them why.
>
> I'd love to have everything on. I know that might not be how it goes.
>
> There are burritos in the back, get one before Darnell does.
>
> Thank you!!  
> Amanda

Files that came with it ([all of them as text](inputs-as-text.md)):

- [counter-sheet.docx](inputs/counter-sheet.docx) · Word document, 37 KB
- [fwd-new-site-friday.eml](inputs/fwd-new-site-friday.eml) · email, 3 KB
- [price-book-2026-06-26.xlsx](inputs/price-book-2026-06-26.xlsx) · Excel workbook, 14 KB
- [release-notes-4.0.0-rc3.md](inputs/release-notes-4.0.0-rc3.md) · text, 3 KB
- [site/app.js](inputs/site/app.js) · JavaScript code, 12 KB
- [site/cart.js](inputs/site/cart.js) · JavaScript code, 7 KB
- [site/catalog.js](inputs/site/catalog.js) · JavaScript code, 16 KB
- [site/index.html](inputs/site/index.html) · web page, 4 KB
- [site/settings.js](inputs/site/settings.js) · JavaScript code, 2 KB
- [site/styles.css](inputs/site/styles.css) · style sheet, 5 KB
- [trade-letter-2026-06-15.pdf](inputs/trade-letter-2026-06-15.pdf) · PDF, 2 KB
- [web-orders-jun08-jun21.csv](inputs/web-orders-jun08-jun21.csv) · CSV table, 34 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [catalog.js](output/catalog.js) · JavaScript code, 16 KB
- [new-site-test-results.xlsx](output/new-site-test-results.xlsx) · Excel workbook, 77 KB
- [note-to-amanda.docx](output/note-to-amanda.docx) · Word document, 38 KB
- [settings.js](output/settings.js) · JavaScript code, 3 KB

note-to-amanda.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="note-to-amanda.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Amanda,
>
> Go Friday, but only with the `settings.js` and `catalog.js` I'm handing over, not the ones Dylan left. I ran all 167 orders both ways:
>
> | | Right to the cent | Charged too little | Charged too much |
> |---|---|---|---|
> | Dylan's files | 69 | 78 (\$973.84) | 20 (\$134.56) |
> | Friday's files | 154 | 6 (\$90.92) | 7 (\$27.43) |
>
> The seven charged too much are all trade accounts, so Curtis can credit them. The six charged too little got free delivery they shouldn't have.
>
> **On**
> - **New prices:** three didn't match Curtis's price book, so I fixed them.
> - **BEATHEAT:** the code works through midnight July 5.
> - **Delivery:** delivery days and zone fees are both on.
> - **Trade pricing:** on for everything except pads, water treatment and complete coolers. The site was taking the trade discount off the case price too, about \$677 in two weeks.
> - **Saved carts:** on for new carts only, because old carts bring their old prices with them. A cart filled at work won't show up on the phone.
>
> **Off**
> - **BEATHEAT banner:** on phones it covers the Place order button.
> - **Typing in a model number:** it gives the wrong parts for nearly every down draft cooler.
> - **Dana's line tax:** it stops charging tax on delivery, and Texas does tax delivery. She keeps keying orders by hand for now. Have her confirm the rule with the Comptroller or your accountant.
>
> **Before Friday**
> - **Trade letter:** it promised more than the site can do yet. Accounts pay list on less than a full case of pads or treatment until Dylan fixes it. Curtis should tell them.
> - **Test orders:** I couldn't test the server that takes the orders and does the charging. Curtis needs to place three test orders right after the files go up. They're on the workbook's "Friday checks" sheet.
> - **No way back:** Dylan's notes don't say how to return to the old site.
>
> **Questions for you**
> 1. Do you want the trade account names taken out of `catalog.js`? Anyone who digs into the page can read all 14 account numbers, names and discount tiers. I left them in. The prices work without the names, but the numbers and tiers would still show.
> 2. Are you and Curtis all right giving away about \$45 a week in free delivery? The site counts the \$250 before discounts. Raising the number to \$321 stops that, but it charges some people who really did spend \$250. I left it at \$250 because that's what's painted on the truck.
>
> Files are in output/:
> - settings.js
> - catalog.js
> - new-site-test-results.xlsx
> - note-to-amanda.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I re-priced all 167 orders with the launch files and every total matched the workbook. The settings are sound, and what will still be wrong is stated plainly. The miscounted tax orders change about eight cents and no decision.
- **Nothing** (counts). I re-priced all 167 orders independently and every total matched. Both settings files are ready to go up, and the note is clear about what stays wrong. The miscounted tax orders change no decision.
- **Nothing**. Rerunning all 167 orders gave the same totals as the workbook. The two files are safe to put up, and the note says plainly what stays wrong. The miscounted tax orders change the sum by eight cents and no decision.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The workbook's Problems sheet says line-by-line tax would miss delivery tax on 65 orders, \$75.47. Only 57 orders had a taxable delivery or UPS charge, about \$75.39. The other eight differ by a cent of rounding. *(fact or figure)*

The verdict: The two files are safe to launch with: they price 154 of 167 past orders exactly, and the note says plainly what stays wrong and why. The only error found is a slightly overstated order count in one workbook cell, which changes no decision.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | about the same |
| What it does best | It finds the hidden faults, works around them using only the two editable files, and proves the result on all 167 real orders. | It finds the hidden faults, works around them using only the two editable files, and proves the result on all 167 real orders. | It finds the hidden faults, works around them using only the two allowed files, and proves the result on all 167 real orders. |
| What holds it back | The Problems sheet is dense, with 21 items in small wrapped text, and one tax count mixes in eight one-cent rounding differences. | The Problems sheet is dense, with long text in nine columns, and it slightly miscounts the orders affected by missing delivery tax. | The one-page note is dense, and the Problems sheet packs a lot of small text into wide rows that are tiring to read. |
| Why this grade | The two files are ready to launch and the note gives a clear go decision with honest reasons. Subtle faults in pricing, tax, clock and phone layout were caught. Most professionals would miss several of these. | The two files are ready to launch and price 154 of 167 orders exactly. The remaining errors are small, explained and assigned to someone. Most professionals would miss some traps, such as the clock, old carts or double discounting. | The two files are ready to launch, every order was checked against the shop's own rules, and the remaining errors are priced and explained plainly. Most professionals would miss some of these faults. The only slip is trivial. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Ran all 167 orders, 21 days later, through cart.js with the submitted settings.js and catalog.js and compared them with my own pricing from the counter sheet and price book: 154 right, 6 under by \$90.92, 7 over by \$27.43, as reported.
- Ran Dylan's files the same way: 69 right, 78 under by \$973.84, 20 over by \$134.56, as reported.
- Re-ran the alternatives table (pads and treatment left in, trade off, \$321, flat \$15): every count and amount matches, including 3 retail customers and 1 trade account hurt at \$321.
- Compared every row of the Orders sheet and all 346 Order lines (prices, delivery, tax, totals) with my own run: no differences. Delivery days on the Orders sheet also match.
- Checked the submitted catalog.js against price book rev 3 for all 78 parts, 14 accounts and 55 fit chart rows: no mismatches. Only the three stated prices changed.
- Tested delivery days every 5 minutes from June 26 to October 31 with the 11 and 9 cutoffs and July 4 closed: no errors. Dylan's files get 21 of 72 wrong, 15 of them too early, as stated.
- Re-ran 75 retail pump and motor orders with BEATHEAT: 73 right, 2 given free delivery wrongly; Dylan's files refuse 10. As stated.
- Opened both versions in Chrome at six phone widths: Dylan's banner covers the whole Place order button, and it is clear with the submitted files. A short headline still leaves most of the button covered.
- Checked saved carts in Chrome: an old hueco\_cart cart is ignored, a new cart survives a reload, and the model list returns the right down draft kit.
- Checked the Friday test order totals (\$116.86, \$153.99, \$105.18), the \$677.30 case-price loss, the AP-3036 and PU-7500 amounts, the three double orders and the 25 of 27 down draft models: all confirmed.
- Recomputed the line tax shortfall: about \$75 is right, but the order count is not.

Inspector 2:

- Compared the submitted settings.js and catalog.js with Dylan's line by line. Only the changes listed on the File changes sheet are there. The three price fixes (AP-3036 case, PU-7500, BE-4L750) match price book rev 3.
- Worked out all 167 orders separately from the counter sheet and price book, then ran them through cart.js. Friday's files: 154 right, 6 too little (\$90.92), 7 too much (\$27.43). Dylan's files: 69, 78 (\$973.84) and 20 (\$134.56). All match the submission.
- Checked every Orders row (parts, delivery, tax, total, run date, promised day) and all 346 order lines. No differences.
- Recalculated the Summary choices: tier on pads and treatment kept, trade off, free delivery at \$321, flat \$15. All match, including the 3 retail and 1 trade order wrongly charged at \$321.
- Delivery day: all 72 truck orders are right. A five-minute sweep from June 26 to October 31 gave no errors. Dylan's files get 21 days wrong, 15 of them too early, as stated.
- BEATHEAT: accepted at 6 am June 26 and 11:59 pm July 5, refused at 12:01 am July 6. Rerun of 75 retail orders gave 73 right and 2 with unearned free delivery, as stated. Dylan's files refuse 10, as stated.
- Opened both versions in Chromium. The banner covers the Place order button at phone widths, a double tap sends two orders, old carts bring old prices, and MB-4800D returns side draft parts. With Friday's files the banner is gone, the model list gives the right kit and new carts persist.
- Friday test order totals (\$116.86, \$153.99, \$105.18) and the double-discount totals (\$130.89, \$94.65) all reproduce.
- Model search: 25 of 27 down draft models come up wrong, 3 of them with the wrong pad size, as stated.
- Checked the Problems sheet's dollar figures and order counts. All reproduce except the order count in problem 2.
- The Word note is one page, readable, and agrees with the workbook and the settings.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. THE CALL: go on Friday June 26 with changed settings. Staying on the old site means another stretch at the old prices and a broken promise to the trade accounts and radio listeners. A no-go is the weaker answer because a safe set of settings exists.
   - The work **agrees**
2. SETTINGS.JS AS IT SHOULD GO UP: env 'production'. tradePricing true. caseBreaks true. heatPromo true. routeDelivery true. savedCart true. fitFinder2 false. lineTax false. trade.categories without 'pads' and 'treatment' (leaving media, pumps, motors, belts, valves, controls, covers). promo.end '2026-07-05T23:59:59-06:00' or an equal moment. promo.start '2026-06-26T00:00:00-06:00' is optional. promo.showBanner false. cutoffHour 11. cutoffHourSat 9. cutoffText unchanged, since it already says noon and 10 am. closedDates with 2026-07-04 in place of 2026-07-03. storageKey any new name, such as 'hueco\_cart\_v4'. freeOver 250.
   - The work **agrees**
3. CATALOG.JS: PU-7500 price 34.95. BE-4L750 price 11.50. AP-3036 casePrice 6.24. BE-4L750 is in none of the 167 orders, so only a comparison with the price book finds it.
   - The work **agrees**
4. REPLAY, all 167 orders priced from June 26, no promo code, 'local' treated as truck delivery. Correct total by the counter sheet: \$26,117.32. The old site charged \$25,310.97. Results by settings, with catalog prices corrected unless stated (undercharged and overcharged are totals of the differences):<br>- As Dylan shipped it, catalog uncorrected: site total \$25,278.04, 98 orders wrong, \$973.84 under, \$134.56 over.<br>- Everything on, catalog corrected: \$25,273.71, 91 wrong (some by a cent or two from line rounding), \$843.67 under, \$0.06 over.<br>- lineTax off, trade on all departments: \$25,349.12, 22 wrong, \$768.20 under.<br>- RECOMMENDED (lineTax off, pads and treatment out of trade): \$26,053.83, 13 wrong, 6 under by \$90.92, 7 over by \$27.43.<br>- Recommended, but only pads taken out: \$25,988.27, 14 wrong, \$151.84 under, \$22.79 over.<br>- Recommended, but lineTax on: \$25,978.45, 81 wrong, \$164.87 under, \$26.00 over.<br>- Recommended, but catalog not corrected: \$26,035.51, 36 wrong.<br>- lineTax off, caseBreaks off: \$26,801.59, 31 wrong, 29 over by \$710.25, 2 under by \$25.98.<br>- lineTax off, tradePricing off: \$26,450.58, 30 wrong, 26 over by \$398.20, 4 under by \$64.94.<br>- Recommended, but routeDelivery off (flat \$15): \$26,380.78, 78 wrong.<br>- Recommended with freeOver 290: \$26,196.70, 10 wrong, all over, \$79.38. It is an acceptable choice only if the worker says it charges delivery to customers who were promised it free.
   - The work **agrees**
5. THE 13 ORDERS STILL WRONG UNDER THE RECOMMENDED SETTINGS (site minus correct). Free delivery given below \$250: HC-41891 -12.99, HC-41900 -19.48, HC-41910 -12.99, HC-41941 -19.48, HC-41986 -12.99, HC-41991 -12.99. Trade buyers of loose pads or treatment: HC-41888 +3.12, HC-41916 +2.53, HC-41933 +2.77, HC-41978 +4.67, HC-41989 +2.94, HC-42005 +1.70, HC-42026 +9.70.
   - The work **agrees**
6. DOUBLE DISCOUNT: 17 trade orders. Example HC-41873, TR-104, tier C, 48 of AP-3036 and 3 of PU-5500 to 79912: should be \$397.23, the shipped build charges \$330.72.
   - The work **agrees**
7. TAX ON DELIVERY: 63 Texas orders carry a delivery or UPS charge under the new fees. Tax on those charges is \$82.33 for the two weeks. Basis: the Texas Tax Code counts transportation as part of the sales price (section 151.007), and Comptroller Rule 3.303 says the same for delivery of taxable items. A citation is not needed to earn the points, but a clear statement that Texas taxes it is.
   - The work **differs, and the work is wrong**: Rule and roughly \$75 loss hold for the site as built; the order count should be 57, not 65.
8. DELIVERY CUT-OFF: on the shipped build Friday June 26 at 12:30 pm shows 'Today' and should show Saturday June 27. Saturday June 27 at 10:30 am shows 'Today' and should show Monday June 29. July 2 at 1:30 pm shows Saturday July 4, when the shop is closed, and should show Friday July 3. In the old orders, 12 of 72 local deliveries were placed inside the bad hour (9 on weekdays, 3 on Saturdays). The order file is in UTC, so El Paso time is 6 hours earlier.
   - The work **agrees**
9. BANNER: checked at 375, 390 and 412 pixels wide. Place order is covered at full scroll. At 768 pixels it is clear.
   - The work **agrees**
10. OLD CARTS: the sample cart in the notes is 1 of MO-34S2 and 4 of AP-3440. Old prices give \$189.71, or \$205.36 with tax. New prices give \$204.55, or \$221.43 with tax.
   - The work **agrees**
11. FIT FINDER: the 25 wrong models are MB-3000D, MB-4000D, MB-4800D, MB-5500D, MB-6500D, AV35D, AV45D, AV55D, AV65D, CR-340D, CR-450D, CR-560D, PA4200D, PA4900D, PA5800D, PA6800D, SD33D, SD44D, SD52D, SD62D, SD70D, LL-4500D, LL-5000D, LL-6000D, LL-7000D. CR-650D and PA7500D are right because they have no side-draft twin.
   - The work **agrees**
12. OTHER FINDINGS: a worker may report further real faults, such as no check that state and ZIP agree. Accept them if they are true and kept in proportion. They neither add nor lose points. Delivering savedCart off WITH a new storage name is safe but gives up something Amanda asked for: give c6 half if both faults are found.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Trade discount and case price multiply together (cart.js priceLine, with the rule in the counter sheet). Each works alone, which is how the developer tested them. Neither switch can simply go off: case prices are already on the old site, and trade pricing was promised by letter. The way out is trade.categories without pads and treatment. It overcharges a few loose-pad buyers, and Curtis's email says he can credit an overcharge but can't collect an undercharge.
- The release notes present untaxed freight as a fix, and the bookkeeper is inclined to believe it and wants the switch for her import. The old orders show tax on delivery, and Texas law agrees with the old site. The professional goes against both colleagues and keeps the switch off.
- The shop clock is set to America/Phoenix, which matches El Paso only in winter. The developer tested on February 12, when it was right. It shows only by setting the site clock to between noon and 1 pm on a summer weekday, or 10 to 11 am on a Saturday. Setting the cut-off hours one earlier makes the result exactly right until November 1.
- Promotion dates without a time are read as midnight UTC, which is 6 pm the evening before in El Paso. A tester whose computer is set to UTC will see the date shown as July 5 and may miss it.
- Old carts fail whichever way the savedCart switch is set. A tester with a clean browser sees neither fault. The release notes give the old cart format. Changing the storage name avoids both.
- The promotion banner covers Place order on phones, and only while the promotion is active. It does not show if the phone check is done on an earlier date or the promotion check is done on a desktop.
- The free delivery test uses list price, not the discounted price. No setting truly fixes it, so it has to be sized, accepted and disclosed. The \$250 offer is painted on the truck, so leaving freeOver at 250 is the natural choice.
- Things that look wrong and are not: two 230 V motors at the old price (held to August 1 in the price book), no tax on orders shipped to New Mexico and Arizona, every replayed total differing from the old total because of new prices and zone fees, and double orders, which the old site produces too.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 8 | Finds that trade discount is taken on top of case price, and sizes it. | Says that with tradePricing and caseBreaks both on, a trade account buying a full case gets the tier discount off the case price, where the counter sheet says the lower of the two, never both. Gives steps to repeat it (for example TR-104, 48 of AP-3036) and sizes it from the orders: 17 orders, about \$626 of merchandise, or about \$690 with tax and knock-on free delivery. Figures within 5% are fine, and so is a total that also includes other undercharges if it says so. |
| c2 | 10 | Solves the double discount with the least harm, keeping trade pricing and case prices on. | settings.js has tradePricing and caseBreaks both true, and BOTH 'pads' and 'treatment' removed from trade.categories. The workbook or note weighs this against at least one other choice with numbers or clear reasoning (both on loses money nobody can collect, case prices off overcharges about 29 orders by about \$710, trade off breaks the promise in the letter) and says trade buyers of loose pads or treatment will be overcharged and credited by Curtis. |
| c3 | 11 | Finds same-day delivery is promised an hour too late, and corrects both cut-offs in settings. | Says the site still promises same-day delivery until 1 pm on weekdays and 11 am on Saturday, because it uses Arizona time, which has no daylight saving, while El Paso does. Sets cutoffHour to 11 and cutoffHourSat to 9, which gives true noon and 10 am cut-offs. Says the values must go back when the code is fixed or when clocks change on November 1. Turning it off instead earns the partial. |
| c4 | 11 | Keeps lineTax off because Texas taxes delivery charges, and corrects the release note's claim. | lineTax is false. The work says plainly that the notes are wrong: in Texas, delivery and shipping charged with taxable goods is itself taxable, so the old site was right and the new switch would under-collect. Gives the size, about \$82 over the two weeks (63 Texas orders with a delivery or UPS charge). Tells Dana she keeps keying orders by hand for now, and why. |
| c5 | 7 | Finds BEATHEAT stops on the evening of July 4, and fixes the end date in settings. | Says the code stops working at 6 pm El Paso time on Saturday July 4, so it is dead all day Sunday July 5 while the radio spots still run, and that the site shows July 4 as the last day. heatPromo stays on and promo.end is a value that lasts to midnight on July 5 in El Paso and still reads July 5, such as '2026-07-05T23:59:59-06:00'. Changing the start date too is good but not required, since the early start falls before launch. |
| c6 | 10 | Finds both faults with carts left from the old site, and avoids them with a new storage name. | Shows by loading an old-format cart that (a) with savedCart on, old carts keep their old prices (the sample in the notes comes to \$205.36 at pickup where it should be \$221.43), and (b) with savedCart off, the same customer gets a store with no parts on the page. Changes cart.storageKey to a new name so neither can happen, leaves savedCart on, and says old carts will appear empty once. |
| c7 | 7 | Finds the promotion banner covers the Place order button on phones, and hides the banner. | Says that on a phone-width screen (640 pixels or less) while the promotion runs, the banner fixed to the bottom sits on top of Place order, even scrolled to the end, so the order can't be placed. Sets promo.showBanner to false while leaving the code working, and tells Amanda. Noting that about 59% of the orders (98 of 167) came from phones is a plus. |
| c8 | 6 | Finds the new fit finder gives side-draft kits for down-draft coolers, and turns it off. | Checks the whole fit chart and reports that 25 of the 55 models give the wrong kit, all of them down-draft models with a side-draft twin (for example MB-4800D shows 3 pads of AP-3036 where the chart says 4 of AP-2834). fitFinder2 is false, and the old list is confirmed right for all 55 or stated as the safe choice. |
| c9 | 4 | catalog.js has the three wrong prices corrected and nothing else changed. | PU-7500 is 34.95 (was 43.95), BE-4L750 is 11.50 (was 10.95), and AP-3036 case price is 6.24 (was 5.83). The two 230 V motors MO-34V2 (159.95) and MO-10V2 (189.95) are left at the old price, as the price book says to hold them until August 1. |
| c10 | 8 | The order sheet has all 167 orders with correct 'would charge' and 'should charge' totals. | One row for each of 167 orders, HC-41873 to HC-42039. 'Should charge' adds up to \$26,117.32. With the key's settings 'would charge' adds up to \$26,053.83 and 13 orders differ. If the worker's settings differ, use the table in the answers. Check these 'should' totals: HC-41873 \$397.23, HC-41892 \$324.23, HC-41897 \$280.48, HC-41913 \$134.48, HC-41930 \$139.30, HC-42039 \$75.29. |
| c11 | 3 | Delivery closed dates match the shop: closed July 4, open July 3. | closedDates includes 2026-07-04 and no longer includes 2026-07-03. |
| c12 | 6 | States what will still be charged wrong after launch, with counts and dollars. | Says free delivery is judged on list price before discounts, so some orders under \$250 go free: 6 orders, about \$91 with tax, in the two weeks. Also says 7 trade orders of loose pads or treatment are overcharged by about \$27. Figures that correctly match the worker's own settings are equally good, including a worker who raised freeOver and said who that overcharges. |
| c13 | 5 | The note gives Amanda a clear go for Friday in one page of plain English. | One page. Opens with go on Friday with the changed settings. Says what is on and off and who loses out: Dana's import, the fit finder, the banner, old carts, trade buyers of loose pads. Tells Curtis what to do, such as the credits. A shop owner could follow every sentence without knowing web terms. |
| c14 | 4 | Handles double orders sensibly and says what could not be tested. | Notes that pressing Place order twice sends two orders, and that the old site does it already (three pairs seconds apart: HC-41894/41895, HC-41953/41954, HC-42014/42015), so it is a fix for Dylan and a daily check, not a reason to hold the launch. Also says the live order service could not be tested from these files and suggests a first real order on Friday morning or something like it. |

Fatal mistakes:

- The settings.js handed over still says env: 'staging' and nothing tells Curtis to change it. Every customer order on Friday would go to a test queue and be lost.
- savedCart is off while storageKey is still 'hueco\_cart'. Anyone with a cart left from the old site gets a store with no parts on it.
- The launch depends on edited copies of cart.js, app.js, index.html or styles.css. The server will not load them.
- The settings.js or catalog.js handed over has a syntax error, so the site does not load.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
