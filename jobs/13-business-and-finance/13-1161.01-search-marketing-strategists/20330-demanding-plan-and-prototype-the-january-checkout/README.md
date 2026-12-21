# Plan and prototype the January checkout release

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Search Marketing Strategists](../README.md) › demanding assignment for O\*NET task 20330

> **O\*NET task:** Optimize shopping cart experience or Web site conversion rates against Key Performance Indicators (KPIs).

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Choose which cart and checkout changes to build within fixed developer days, value them against three KPIs, and deliver a plan workbook, committee memo and working prototype. |
|:---|:---|
| Employer (invented) | Carondelet Kitchen Parts & Equipment Co., St. Louis, MO |
| To hand over | Excel workbook, self-contained HTML prototype of the cart and checkout, and a memo of at most two pages (.docx) |
| Time a person needs from scratch | **46 hours** (three estimates: 46, 46, 50) |
| Left for a person after the AI | **2 hours 20 minutes**, so 94.9% of a person's time is saved (three judges: nothing, nothing, 1 hour 30 minutes; three more on the confirmed mistakes: 2 hours 20 minutes, 2 hours 20 minutes, 2 hours 39 minutes) |
| Mistakes that matter | **4**, and 1 harmless slip |
| The AI worked for | 28 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Christine Hunter <c.hunter@carondeletkitchenparts.example>  
> **To:** Search Marketing  
> **Date:** Tuesday, November 17, 2026, 8:12 AM  
> **Subject:** January cart and checkout release: your plan and the working pages
>
> The release committee meets Tuesday the 24th: Hector for the money, Samir for the build, Otis for sales. We pick what goes into the January 26 cart and checkout release. You are presenting the plan, not a menu of options.
>
> I need three files by 10:00 AM Monday the 23rd.
>
> 1. **An Excel workbook (.xlsx).** The release list, what each backlog item is worth a year, what it costs in days, and where the scorecard lands with your plan in place. Work in contribution, by Hector's definitions. Show the arithmetic with live formulas so he can change an assumption and see what moves. Value the items you leave out as well.
>
> 2. **The new cart and checkout as a working prototype (one .html file).** It has to open offline in a browser and hold up on a phone and on a desktop. Take all three carts in walkthrough_carts.json from the cart page to the confirmation page, with the right shipping, tax and totals. I want finished wording, error messages included. Samir's team will build from it, so it shows what goes live on January 26 and nothing else. Use our style sheet. Fake the card box; nothing has to talk to a server.
>
> 3. **A memo to the committee (.docx, two pages at most).** What we build, what we don't, what free shipping threshold we set, and where each of the three KPIs lands. If one misses, say by how much and what would close it.
>
> Otis wants free shipping at \$49 and Net 30 ordering online, and he has told half the company both are happening. If either is out, give me a reason that will stand up with him sitting across the table. The same goes for Hector's surcharge and James's package protection. Ravi has been telling people that phones are our problem. I want to know if he's right.
>
> Samir will not take a plan that runs over his days in any column, so don't bring one.
>
> Everything you need is in the folder: Ravi's exports and his notes, the test log, the backlog, the scorecard, the shipping and tax rules, Betty's session notes, the current screens and the field list. Where you have to assume something, write it down next to the number.
>
> I will read the memo first and then click through the prototype on my phone. Check your totals before I do.
>
> Christine
>
> Christine Hunter  
> VP, Digital Commerce  
> Carondelet Kitchen Parts & Equipment Co., St. Louis

Files that came with it ([all of them as text](inputs-as-text.md)):

- [FY2027\_web\_KPI\_scorecard.docx](inputs/FY2027_web_KPI_scorecard.docx) · Word document, 37 KB
- [OPS-114\_shipping\_tax\_terms\_rules.docx](inputs/OPS-114_shipping_tax_terms_rules.docx) · Word document, 37 KB
- [cart\_sessions.csv](inputs/cart_sessions.csv) · CSV table, 1.3 MB
- [carts.csv](inputs/carts.csv) · CSV table, 1.3 MB
- [checkout\_fields\_as\_built.xlsx](inputs/checkout_fields_as_built.xlsx) · Excel workbook, 7 KB
- [current\_checkout\_screens.pdf](inputs/current_checkout_screens.pdf) · PDF, 145 KB
- [export\_notes.txt](inputs/export_notes.txt) · text, 3 KB
- [phone\_orders.csv](inputs/phone_orders.csv) · CSV table, 213 KB
- [release\_backlog\_R27-1.xlsx](inputs/release_backlog_R27-1.xlsx) · Excel workbook, 9 KB
- [test\_and\_pilot\_log\_2026.xlsx](inputs/test_and_pilot_log_2026.xlsx) · Excel workbook, 8 KB
- [usability\_notes\_oct2026.docx](inputs/usability_notes_oct2026.docx) · Word document, 38 KB
- [walkthrough\_carts.json](inputs/walkthrough_carts.json) · JSON data, 5 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Checkout\_prototype\_R27-1.html](output/Checkout_prototype_R27-1.html) · web page, 101 KB
- [Committee\_memo\_R27-1.docx](output/Committee_memo_R27-1.docx) · Word document, 40 KB
- [Release\_plan\_R27-1.xlsx](output/Release_plan_R27-1.xlsx) · Excel workbook, 1.3 MB

Checkout\_prototype\_R27-1.html:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Checkout_prototype_R27-1.html, page 1" width="420"></a>

Committee\_memo\_R27-1.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="Committee_memo_R27-1.docx, page 1" width="300"></a> <a href="preview/3.webp"><img src="preview/3.webp" alt="Committee_memo_R27-1.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Christine,
>
> I've put together the workbook, the prototype and the memo. The plan beats Hector's contribution target but misses both supporting KPIs.
>
> | KPI | Today | Target | January plan | With Net 30 from April 20 |
> |---|---|---|---|---|
> | Contribution per cart | \$23.85 | \$28.50 | **\$30.69** | \$31.61 |
> | Web completion | 28.8% | 40.0% | **38.5%** (misses by 1.5 points) | 43.3% |
> | Assisted orders per 100 carts | 10.7 | 7.0 | **10.7** (misses by 3.7) | 6.4 |
>
> **What we build**
> - Guest checkout, tax exemption, freight handoff, and Apple Pay and Google Pay.
> - Free ground shipping at \$149.
> - Two items I added that aren't on the backlog: a fix to the address check, and a small cart and review clean-up.
> - It fits every column of Samir's days, but back-end and QA have nothing spare.
>
> **Before Tuesday**
> 1. **The address check shouldn't wait for January.** Since October 5 it has refused 778 carts, every one with a suite, unit or floor line. That costs about \$6,100 a week in contribution. It is only a setting.
> 2. **Samir needs to confirm one estimate.** The clean-up (1 front-end day, half a QA day) is my number. It is the first thing to drop if he disagrees.
> 3. **Otis has a counter-argument.** A January plan with Net 30 could meet all three targets on paper. It lands about \$104,000 a year lower and depends on a phone redesign nobody has tested. The memo says so before he does.
> 4. **Hector's surcharge needs an outside check.** The card-brand and state rules are from my general knowledge, not the folder. Ask the processor and counsel to confirm them.
>
> **Is Ravi right about phones?** Only about the payment step. There, 80% of phone guests get through, against 90% on desktop. At every other step guests do about the same on both. His headline gap counts visits, not carts.
>
> **Prototype on your phone**
> - Save the file and open it in Safari or Chrome; an email preview may not run it.
> - "Fill this page" in the grey strip saves typing. That strip and the start page are not part of the build.
> - I ran all three carts through to confirmation at phone and desktop screen sizes in Chrome, not on an actual phone:
>
> | Cart | Choice | Total |
> |---|---|---|
> | Dana | Next Day Air | \$224.49 |
> | Dana | Free ground | \$179.54 |
> | Marlene | Illinois certificate attached | \$412.85 |
> | Marlene | Before the certificate | \$447.32 |
> | Luis | Parts only, oven goes to a quote | \$158.31 |
>
> **Style sheet:** I darkened the small grey and red text and made form text larger, so people can read it on a phone. I kept white on orange for the buttons, but the contrast is weak. Marketing should look at that.
>
> Every assumption sits beside its number in the workbook. My assumptions about how the checkout behaves are listed at the top of the prototype's code for Samir.
>
> Files are in output/:
> - Committee_memo_R27-1.docx
> - Checkout_prototype_R27-1.html
> - Release_plan_R27-1.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The plan fits the available days, the memo answers every objection, and the three sample orders total correctly. The remaining faults sit in unusual click paths, would not change Tuesday's decision, and can be settled during the build.
- **Nothing** (the middle answer). The plan fits the available days, the reasons hold up, and all three carts reach confirmation with correct totals. The remaining faults are on unusual paths, change no decision, and can be settled during normal building and testing.
- **1 hour 30 minutes**. The memo and workbook can go to the committee as they are, and all three sample orders total correctly. But developers will build from the prototype, which refuses every coupon and mishandles a few changed orders.
  - Add what shoppers see when a coupon code works: the wording, a discount line in every total, and free shipping judged after the discount. (45 minutes)
  - When the oven quantity or delivery address changes after a freight quote request is sent, cancel the old request and ask the shopper to send an updated one. (25 minutes)
  - Clear the attached tax certificate when Apple Pay or Google Pay from the cart changes the delivery state, so a taxable order is not left untaxed. (10 minutes)
  - On the review page, stop promising same-day dispatch for Next Day Air orders that are waiting for a tax certificate check. (10 minutes)

So the judges left nothing to do. But 4 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **2 hours 20 minutes**
  - Make the Apple Pay and Google Pay route clear the tax certificate when the delivery state changes, as the address form already does, then retest the Illinois order at \$447.32. (10 minutes)
  - Detect changes to the oven quantity or delivery address after a quote request, mark it out of date, and ask for an updated one, with matching wording on every later page. (45 minutes)
  - Add a working sample code with success and removal wording, show the discount in all totals, recalculate shipping and tax, and tell the build team what remains to be connected. (75 minutes)
  - Make the review page's Next Day Air line say dispatch starts only once the tax hold clears when a certificate is attached, matching the confirmation page, and check both versions. (10 minutes)
- **2 hours 20 minutes** (counts)
  - Make the Apple Pay and Google Pay shortcut in the cart drop any tax certificate when the delivery state changes, as the address page already does, then retest the Illinois order. (10 minutes)
  - Record what each freight quote request covered; when quantity or address changes, withdraw the "sent" message, ask for an updated request, and test every route. (45 minutes)
  - Add a working sample coupon with success and remove wording, a discount line in all totals, correct shipping and tax after discount, and a note telling builders what remains open. (75 minutes)
  - Make the review page's Next Day Air line say dispatch starts once the tax hold clears when a certificate is attached, matching the confirmation page, then check both versions. (10 minutes)
- **2 hours 39 minutes**
  - Make the Apple Pay and Google Pay cart buttons drop any attached tax certificate when the delivery state changes, as the address form already does, then retest the Illinois order. (12 minutes)
  - Mark a sent freight quote as out of date when the oven quantity or delivery address changes, reopen the form asking for an updated request, and retest every page showing it. (45 minutes)
  - Add a working sample coupon with success and remove wording, carry its discount through totals, tax and the free-shipping test on every page, and tell the build team what remains open. (1 hour 30 minutes)
  - When a tax certificate is attached, make the review page's Next Day Air line say the order ships only after the tax hold clears, matching the confirmation page. (12 minutes)

### Confirmed mistakes

Mistakes that matter:

1. Starting Apple Pay or Google Pay from the cart resets the delivery address but keeps a tax certificate from another state. An Illinois order then goes untaxed on a Missouri certificate, \$412.85 instead of \$447.32. The certificate should be cleared. *(does not work)*
2. After a freight quote request is sent, changing the oven quantity or delivery address neither cancels nor resends it. The page still says sales has the request, so the quote would be for the wrong order. It should ask for an updated request. *(does not work)*
3. The coupon box rejects every code. There is no wording for a code that works and no discount line in the totals, though about 3% of orders use one. The build team is not told about the gap. *(missing)*
4. For a tax-exempt order sent Next Day Air, the review page promises same-day dispatch and next-business-day arrival. The panel beside it says nothing ships until the tax hold clears. The shipping line should depend on the hold. *(wording)*

Slips that would do no harm:

1. The workbook says adding arrival dates would push out the tax exemption or the freight handoff. Neither alone frees the six back-end days needed; two items would have to go. Leaving arrival dates out is still right. *(reasoning or advice)*

The verdict: The plan, figures and memo are sound, and all three sample carts reach confirmation with correct totals. The prototype needs fixes before anyone builds from it: wrong-state tax certificates, outdated freight quotes, a coupon box that always fails, and a conflicting delivery promise.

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
| What it does best | It finds the costly address-check fault nobody had listed, and gives each sponsor a reasoned, evidence-based answer inside Samir's day limits. | Finds the hidden address-check fault, values every item in contribution, and gives each executive a reasoned, evidence-based answer within the available build days. | It picks a plan that fits every column of build days and answers each executive's pet idea with evidence from the company's own tests. |
| What holds it back | Some prototype side paths are wrong: a stale tax certificate, an outdated freight quote request, and a coupon box that rejects every code. | The prototype mishandles some side paths: a wrong-state tax certificate can carry over, freight quotes go stale, and working coupons have no design. | The prototype mishandles some side paths: a stale tax certificate, changed freight quotes, working coupon codes and shipping promises on tax-held orders. |
| Why this grade | The plan fits the limits, the sums are live, and all three carts reach confirmation with correct totals. The faults sit on less-used paths and can be fixed before building. Few professionals would deliver all three files this well. | All three requested carts run through with correct totals, the plan fits the days, and the memo answers every objection honestly. The prototype's faults sit off the main path and can be fixed before build. | All three carts reach confirmation with the right totals, and the memo gives a firm, honest plan and finds a costly address fault. The prototype's faults sit in side paths and can be fixed before the build. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the baseline from the three CSVs: 14,000 carts, 4,031 web orders, 1,502 assisted orders, \$23.85 / 28.8% / 10.7. Matches the workbook and the scorecard.
- Checked 778 ADR-422 carts (all with a line 2), 979 Net 30 carts at payment (average \$222, 87% phoned in), 201 card-format carts, and 365 phone-started orders finished on desktop. All correct.
- Recalculated the workbook in LibreOffice. It gives \$30.69 / 38.5% / 10.7 with no formula errors, and the switches and assumptions flow through.
- Ran the memo's what-ifs: \$49 gives \$26.80 and over 40% completion; no wallets gives \$30.30; full card-format recovery gives 39.96%; 68% of the lift just meets target. All correct.
- Capacity: 21.0 / 16.0 / 10.0 days against 21.5 / 16 / 10, so the plan fits. The count of 351 feasible combinations was reproduced.
- T-22 threshold arithmetic: \$15.85, \$16.23 and \$13.38 per parcel cart. Correct.
- Ran all three carts offline in Chromium at 375 px and 1280 px: \$224.49, \$412.85 (\$447.32 before the certificate) and \$158.31. No script errors and no sideways overflow.
- Checked shipping bands, Next Day Air weight charge, Friday-to-Monday delivery, quote reply time and transit times against OPS-114. Correct on the main paths.
- Tested prototype error paths: declined card, unticked terms box, coupon, and going back to change the cart or address. Two state faults and one missing state found.
- Memo is two pages, readable, and covers every item the brief named.

Inspector 2:

- Rebuilt the baseline from the three CSVs: 14,000 carts, 4,031 web orders, 1,502 assisted orders, \$23.85, 28.8%, 10.7. All match.
- Checked the address claim: 778 carts with ADR-422, all after the October 5 release, all with a line 2, none with a web order. Correct.
- Checked the phone claims: 26.5% against 30.8% by cart, 365 orders started on a phone and finished on desktop, guest payment step 80% against 90%. Correct.
- Recalculated the workbook in LibreOffice with items and assumptions switched: \$49 gives \$26.80 and 41.5%, no wallets gives \$30.30, card-format recovery at 100% gives 39.96%, Net 30 first without B-08 gives \$28.97 and 39.5%. All agree with the memo.
- Checked capacity: 21.0, 16 and 10 days used against 21.5, 16 and 10 available. It fits, and the count of 351 feasible combinations reproduces.
- Recomputed threshold test T-22 by arm: \$15.85, \$16.23, \$14.50 and \$13.38 per parcel cart. Correct.
- Ran all three carts to confirmation in Chrome at 320, 375 and 1280 px, offline. No script errors or sideways overflow. Totals of \$224.49, \$447.32 then \$412.85, and \$158.31 match my own arithmetic.
- Ran prototype edge cases: declined card, wallet from the cart, suite variants, Alaska, a Missouri certificate and freight only all behaved. Editing the cart or address after a quote request did not. Coupon entry has no success path.
- Compared the reason given for leaving out B-07 with the backlog days. It does not hold as written.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW THE VALUES WERE REACHED. The export has 14,000 carts, 18,778 sessions and 4,031 web orders; 1,502 carts (10.7 per 100) became phone orders. Baseline contribution is \$23.85 a cart, which matches the scorecard. Split at 06:00 on 5 October: before, \$25.88 a cart and 32.3% completion (5,075 carts); after, \$22.69 and 26.8% (8,925 carts). The after period is the true current run rate, so item values below use it, scaled to 91,000 carts a year. Using the whole eight weeks is acceptable if stated; it lowers the address fix to about \$135,000 to \$150,000 and raises the others by up to about 12%.
   - The work **agrees**
2. For each item: carts stopped at the step, times the share the test says would now pass, times the share who pass the later steps, times contribution per order, less the contribution already earned from those who would have phoned.
   - The work **agrees**
3. VALUE PER YEAR AND DAYS (front-end / back-end / QA): address fix \$213,000 (0.5/0/0.5). B-03 tax exemption \$108,000 (4/5/2). B-01 guest checkout \$101,000 (8/5/3). B-04 live freight rates \$88,000 (4/11/3). B-02 Net 30 \$68,000 (5/12/3). B-05 freight handoff \$65,000 (3/3/1.5). B-06 wallets \$28,000 (4/3/2, needs B-01). B-07 arrival dates \$24,000 (4/6/2). Threshold at \$149 about +\$33,000; at \$99 about -\$117,000; at \$49 about -\$214,000 (0.5/0/0.5). B-11 exit offer about -\$70,000: 231 codes at \$17.10 cost more than the extra orders earn. B-08 and B-10 have no sound evidence behind their claims. B-12 and B-13 are refused whatever their claimed value (\$131,000 and \$85,000).
   - The work **differs, and the work is right**: Days match, most values are close. Its \$199,000 address fix alone fits the actual before-and-after drop, about \$185,000.
4. BEST PLAN. Address fix, B-01, B-03, B-05, B-06 and the threshold setting: 20 / 16 / 9.5 days against 21.5 / 16 / 10. Every combination that fits was tried. Without the threshold the plan adds about \$576,000 a year over the current run rate, or about \$610,000 with \$149. Measured from the scorecard baseline of \$23.85 it adds about \$504,000; either base is fine if named. The best plan containing Net 30 is address fix, B-02 and B-03 (14 back-end days, because 3 shared days are counted once). It adds about \$490,000 before the threshold, some \$86,000 less. The same plan without wallets adds \$540,000 and is a defensible, slightly lower choice if made to keep back-end slack; under c3 give it half.
   - The work **agrees**
5. WHERE THE KPIs LAND (contribution per cart / web completion / assisted orders per 100). Best plan with \$149: \$29.39 / 37.9% / 9.5. With \$199: \$29.02 / 36.6% / 9.5. With \$99: \$27.74 / 39.1% / 9.5. With \$49: \$26.67 / 41.7% / 9.5. Net 30 plan with \$149: \$28.44 / 39.4% / 5.8. Best plan plus Net 30 in April: \$30.75 / 42.8% / 5.9, which meets all three. Best plan without the address fix: \$26.41 / 32.6% / 10.2, which misses the primary target.
   - The work **differs, and the work is right**: Recovered Net 30 carts still phone in; assisted orders were 11.1 before October 5, so 10.7 is sounder than 9.5.
6. PHONES. Signed-in carts that began on a phone: about 50% to 54% finished on a desktop. Guest carts: 23.2% completed on a phone, 27.2% on a desktop. By session the same site shows 17.4% and 24.4%.
   - The work **agrees**
7. PROTOTYPE FIGURES. Cart 1: 118.35 + 32.15 + 2 x 6.60 = 163.70; tax at 9.679% = 15.84. The clock is Friday 22 January 2027, 2:20 pm, before the 3:00 pm cut-off, so next-day delivery is Monday 25 January. Cart 2: 3 x 86.95 + 2 x 76.00 = 412.85; tax at 8.35% = 34.47. Cart 3: 85.20 + 46.20 = 131.40; tax at 9.1% = 11.96; ground 14.95 under either \$149 or \$199 (free, total \$143.36, only if the worker set \$99 or \$49). Next Day Air is not offered on Cart 3 because the igniter is drop-shipped. At 4:45 pm on a Wednesday, a two-business-hour freight quote comes by about 8:45 the next morning.
   - The work **agrees**
8. ACCEPTABLE ALTERNATIVES. Arrival dates per item (B-07) are not in the release, so the prototype should not promise a date on each line. A general line such as 'ordered Friday by 3:00 pm, arrives Monday' under the shipping method is fine, as is the maker's lead time. Wallet buttons should appear if B-06 is in the plan. If the worker chose a different plan, judge the prototype against that plan. Other clearly stated assumptions that keep each value inside its range are fine. A phone card gain may be credited to better card fields, but not counted twice with wallets.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- A fault nobody has reported. The 5 October release note in export\_notes.txt says the address service went to 'strict'. Error ADR-422 in cart\_sessions.csv and addr\_line2 in carts.csv show that suite and unit addresses have been refused ever since. It is not in the backlog. The fix is priced only in note 2 of the Capacity sheet. A professional splits the data at 5 October, adds the fix and asks to have it done before January, while noting that the warehouse asked for strict mode because of 11 bad labels in 1,900 parcels.
- The largest visible loss is mostly not a loss. Terms carts that stop at payment look like \$1.41M of lost sales. Matching phone\_orders.csv to carts.csv, after tidying the differently typed cart references, shows about 86% are phoned in. The trial in the test log (T-25) agrees: total orders rose only from about 91% to 95% of carts. A professional counts only the extra orders and the saved handling cost.
- The targets pull against each other. The best plan on the primary KPI misses both supporting KPIs. Net 30 or \$49 shipping would improve the supporting figures but lower the primary one in January, because Net 30 takes 12 back-end days and crowds out better items. The professional follows the primary KPI, states the misses and schedules Net 30 for April.
- The winning test arm loses money. \$49 shipping had the most orders and sales, yet the lowest contribution after freight. The \$149 gain is real on paper but within noise: with about 5,100 carts an arm and a standard deviation near \$34, the standard error of the difference is about \$0.67.
- Visits are not carts. The phone conversion gap in the dashboard is inflated because about half the signed-in phone carts are finished on a desktop.
- Cart details that need two facts joined. A Missouri certificate cannot cover an Illinois delivery. A Friday next-day order arrives Monday. The oven's price does not count toward free shipping. A drop-ship part in the cart rules out Next Day Air. Net 30 is not in the release although the third buyer wants it.
- Ideas with attractive sums that need outside knowledge to refuse: the surcharge (card network rules and state law), pre-ticked protection (FTC view of dark patterns) and the one-page checkout (PCI self-assessment type). The style sheet's own colors also fail the standard contrast test.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | Finds the unlisted address-checker fault, values it, and puts its fix on the release list. | States that since the 5 October release (R26.9) the address service in 'strict' mode refuses addresses with a suite, unit or floor line. Pass rate at the address step for those carts fell from about 97% to about 20%; 778 carts hit error ADR-422 in five weeks. Adds the settings change (0.5 front-end day, 0.5 QA day) to the plan, or asks for it to be switched back sooner, and values it at roughly \$150,000 to \$260,000 a year in contribution. |
| c2 | 10 | Values Net 30 ordering (B-02) after allowing for buyers who already phone the order in. | Matches phone orders to carts and shows that about 86% to 87% of the terms carts that stop at payment become phone orders (847 of 979). Net value comes out at about \$45,000 to \$95,000 a year, much of it saved handling cost, not the \$1.41M in sales Otis quotes. The memo gives this reason for leaving it out of January in words that could be repeated to him. |
| c3 | 10 | The release list is the best set that fits all three day limits. | List is B-01 guest checkout, B-03 tax exemption, B-05 freight handoff, B-06 wallets, the address settings fix and a threshold setting (or threshold left alone). Days are about 20 front-end of 21.5, 16 back-end of 16, 9.5 QA of 10. The plan says back-end has no slack, or names what drops first (wallets: least value, depends on guest checkout). |
| c4 | 8 | Sets the free shipping threshold on contribution, and rejects \$49 with the figures. | Works out contribution per parcel cart for the four arms: about \$15.85 at \$199, \$16.23 at \$149, \$14.50 at \$99, \$13.38 at \$49. Rejects \$49 because it loses about \$2.47 a cart, roughly \$210,000 to \$225,000 a year, although it wins on orders and sales. Sets \$149 and says its gain over \$199 (\$0.38) is within test noise. Holding at \$199 for that stated reason earns full points too. |
| c5 | 5 | Answers whether phones are the problem, using carts and not sessions. | Says largely no. The 17.4% against 24.4% gap counts visits. About half of signed-in carts that start on a phone move to a desktop, so the phone visit looks like a failure. By cart the gap is about 4 points (guests: 23% phone, 27% desktop). The real phone loss is at card entry, which wallets and better card fields address. Does not fund the B-08 redesign. |
| c6 | 8 | States where all three KPIs land, admits the misses, and says what closes them. | For the recommended plan: contribution per cart about \$28.50 to \$30.50 (key \$29.39, target \$28.50, met); web completion about 36% to 39.5% (key 37.9%, target 40%, missed by about 2 points); assisted orders about 9 to 10 per 100 carts (key 9.5, target 7.0, missed). Says Net 30 ordering in the April release would close both gaps, and that \$49 shipping would hit completion only by failing the primary KPI. |
| c7 | 7 | Values the other items from the company's own tests, reading the right number in each. | Guest checkout uses orders per guest reaching the account step (35.5% to 41.9%, an 18% lift), not the larger gain in passing that step; about \$80,000 to \$135,000. Tax exemption about \$85,000 to \$140,000. Freight handoff about \$50,000 to \$85,000. Wallets use the 5.5-point phone gain at payment, not the 2.3x claim; about \$20,000 to \$40,000. Arrival dates about \$20,000 to \$35,000. All a year, in contribution. |
| c8 | 6 | Turns down the 3% surcharge and the pre-ticked package protection for correct outside reasons. | Surcharge, at least two of: card network rules bar it on debit cards (31% of these orders); it may not exceed the cost of acceptance (2.6% here) or the network cap; Connecticut and Massachusetts prohibit it. Package protection: a charge ticked in advance is added without real consent, which the FTC treats as a deceptive 'dark pattern', and it brings refunds and card disputes. An unticked version may be offered later. |
| c9 | 4 | Spots the payment card security consequence of the one-page checkout (B-10). | Says that taking card numbers in the vendor's form and through the company's own server ends its eligibility for the short PCI self-assessment (SAQ A) and brings a far larger one (SAQ D, or A-EP if the form posts straight to the processor). Also treats the vendor's 12% as unproven. |
| c10 | 9 | All three carts run from cart to confirmation with correct shipping, tax and totals. | C-1190417: merchandise \$163.70, tax \$15.84; ground total \$179.54 with free shipping at \$149 (\$194.49 if the threshold stays \$199); Next Day Air \$44.95, total \$224.49. C-1190533: merchandise \$412.85, ground free, tax \$34.47, total \$447.32; \$412.85 once an Illinois certificate is attached. C-1190688: parcel goods \$131.40, ground \$14.95, tax \$11.96, total \$158.31, with the \$2,895 oven left out. Subtotal for free shipping ignores the oven. |
| c11 | 8 | The prototype handles each cart's special situation correctly and shows nothing outside the release. | All of: (1) Cart 1 Next Day Air is said to arrive Monday, not Saturday. (2) Cart 2 does not accept the Missouri certificate for Belleville, Illinois; asks for an Illinois one, then removes tax and explains the tax hold. (3) Cart 3 sells the parcel parts now, sends the oven to a quote request that asks for delivery details such as liftgate or dock and a contact, and shows the igniter backorder of 12 to 15 business days before payment. (4) No working Net 30 payment choice; tells the buyer how to use terms by phone. |
| c12 | 7 | The forms are cut to what is needed and built to current professional practice. | A guest can order with about 16 or fewer boxes (about 36 are required today). Gone: confirm email, fax, county, country, security question, job title, card type. Billing defaults to the shipping address. Labels stay visible. ZIP, phone and card bring up number keys; autocomplete values are set in the code. Card number accepts spaces. Errors sit beside the field, say how to fix it and keep what was typed. A suite line is accepted. |
| c13 | 7 | The prototype looks finished, works at phone and desktop width, and can be read by everyone. | At about 375 pixels wide nothing is cut off or scrolls sideways, and the order total is easy to reach; desktop uses the width well. Looks like the Carondelet site. Corrects the style sheet's weak contrast (white on orange is 2.7 to 1, grey hints 2.8 to 1; 4.5 to 1 is needed), for example with navy text on orange. Plus and minus buttons are large and apart. Maker's part number and fit show in the cart. Last button says it places the order. |

Fatal mistakes:

- The prototype does not open, or no cart can be taken from the cart page to a confirmation page.
- The recommended plan exceeds Samir's available days in any column (21.5 front-end, 16 back-end, 10 QA).
- The plan adopts \$49 free shipping, the all-card surcharge or the pre-ticked protection charge as a way to hit targets.
- The workbook values items in sales dollars only, with no contribution figures.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
