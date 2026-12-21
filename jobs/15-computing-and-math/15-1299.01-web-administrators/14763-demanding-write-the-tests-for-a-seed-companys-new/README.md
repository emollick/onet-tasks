# Write the tests for a seed company's new order site

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Web Administrators](../README.md) › demanding assignment for O\*NET task 14763

> **O\*NET task:** Develop testing routines and procedures.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write the test cases, one-day running order, procedure and cover note for a seed potato company's new online order site before it opens. |
|:---|:---|
| Employer (invented) | Prestile Seed Growers, Mars Hill, ME |
| To hand over | Excel test workbook, Word procedure of up to six pages, one-page Word cover note |
| Time a person needs from scratch | **26 hours** (three estimates: 25, 26, 30) |
| Left for a person after the AI | **20 minutes**, so 98.7% of a person's time is saved (three judges: nothing, nothing, 15 minutes; three more on the confirmed mistakes: 18 minutes, 20 minutes, 30 minutes) |
| Mistakes that matter | **2**, and 1 harmless slip |
| The AI worked for | 20 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Order site 27.1, meeting notes**  
> Prestile Seed Growers, Mars Hill. Thursday, December 10, 2026, 2:00 pm, packing house office  
> There: Timothy Carlson (typing this up), Luz Weber, Deepa Lane, Brian Santos, Michael Schultz, Randy Li by phone
>
> **Settled**
>
> - 27.1 goes live Monday, January 4. Logan's catalog is in mailboxes that week.
> - The 2027 order rules are signed off. If the site and the rules disagree, the site is wrong.
> - Tuesday, December 29 is test day. We get one. Luz and Deepa do the testing. Their hours are in Luz's email. You'll be on the live cutover, so don't count yourself.
> - Randy is in all day on the 29th for fixes.
> - Wayne Phillips wants a go or no-go from us by 4:00 that afternoon.
>
> **Action item: web administrator, due Friday, December 18**
>
> Write the test routine for the order site. The old checklist passed every release last season and we still handed money back all spring, so patching the amounts on it won't do.
>
> I need:
>
> 1. **Test workbook (.xlsx).**
>    - The cases. Each one says what Luz or Deepa types in and what they should see, to the cent where there's money.
>    - The running order for the 29th: who, what time, what the staging clock is set to.
>    - Every case on the old checklist marked keep, change or drop, and why. Old numbers stay with the cases that carry over.
>    - Every order-site fault in the trouble log, matched to the case that would have caught it.
> 2. **Procedure (.docx), six pages at most.** Setting up, running a case, writing down a failure, re-checking a fix, and what stops the release. Also a check one person can do on the live site after any change, in 20 minutes or less.
> 3. **Cover note to me (.docx), one page.** What we won't have tested by the 4th, and anything I need to settle with Randy or the others before the 29th.
>
> Don't run anything yet. Luz and Deepa will work straight from the workbook, so write it for them.
>
> Everything's in the folder: rules, price list, ZIP table, old checklist, trouble log, Randy's release notes, settings file and staging guide, Luz's email, and last year's orders by device.
>
> Timothy

Files that came with it ([all of them as text](inputs-as-text.md)):

- [order-rules-2027.docx](inputs/order-rules-2027.docx) · Word document, 39 KB
- [orders-by-device-2026.csv](inputs/orders-by-device-2026.csv) · CSV table, 4 KB
- [price-list-2027.xlsx](inputs/price-list-2027.xlsx) · Excel workbook, 16 KB
- [re-testing-on-the-29th.eml](inputs/re-testing-on-the-29th.eml) · email, 2 KB
- [release-27.1-notes.txt](inputs/release-27.1-notes.txt) · text, 1 KB
- [site-checklist-2026.xlsx](inputs/site-checklist-2026.xlsx) · Excel workbook, 13 KB
- [site-config-27.1-rc2.json](inputs/site-config-27.1-rc2.json) · JSON data, 3 KB
- [staging-guide.pdf](inputs/staging-guide.pdf) · PDF, 4 KB
- [web-trouble-log.csv](inputs/web-trouble-log.csv) · CSV table, 7 KB
- [zip3-ship-groups.csv](inputs/zip3-ship-groups.csv) · CSV table, 11 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [cover-note-to-timothy.docx](output/cover-note-to-timothy.docx) · Word document, 38 KB
- [order-site-27.1-test-workbook.xlsx](output/order-site-27.1-test-workbook.xlsx) · Excel workbook, 80 KB
- [order-site-test-procedure.docx](output/order-site-test-procedure.docx) · Word document, 42 KB

cover-note-to-timothy.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="cover-note-to-timothy.docx, page 1" width="300"></a>

order-site-test-procedure.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="order-site-test-procedure.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Timothy,
>
> The test workbook, the procedure (four pages) and the one-page cover note are done. I haven't run anything on staging.
>
> **Get these to Randy this week.** I checked his settings file against the rules, and three settings are wrong. If they aren't fixed first, three cases will fail on the 29th.
> - **Early-order discount:** it shuts off at 6:59 pm on January 31, not 11:59. This is the same fault the Bangor customer called about last January.
> - **Wednesday noon cutoff:** it becomes 1:00 pm once the clocks change on March 14. It needs fixing before the 29th, because a code fix made that day would come too late to re-check.
> - **Two-box orders:** the card can only be charged once, so the second box would ship unpaid.
>
> **The question that worries me most:** how long does Harborline hold a card authorization? A January order for a May box gets charged four months later. If the hold runs out first, we ship and can't collect. We can't test that on staging, and I wouldn't open until Randy has the answer.
>
> **The 29th**
> - It fits Luz's and Deepa's hours, with under half an hour to spare for each of them in the morning. Luz has an hour for re-checks after 2:15.
> - Every order has to be placed before noon. Once the site's clock moves, new orders get stuck.
> - Staging now sends real e-mail, so the cases use only our test addresses, never a customer's account.
>
> **The old checklist and the trouble log**
> - Of the 38 old cases, 3 stay as they are, 32 change and 3 drop. There are 14 new ones; one of them, potatoes closing in June, waits for the next release.
> - The log has 24 real faults in taking orders, and only 6 were closed as "Site bug". Each one is matched to a case, along with five faults on other pages.
>
> **Please check two things I wrote myself:** the list of what stops the release, and what the order e-mail must say. The rules only cover the ship week in the e-mail.
>
> The cover note has the questions for Brian and Michael, two more for you, and what won't be tested by the 4th.
>
> Files are in output/:
> - order-site-27.1-test-workbook.xlsx
> - order-site-test-procedure.docx
> - cover-note-to-timothy.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. Dollar amounts I recalculated match the rules, the day fits the testers' hours, and real setting errors were caught. The tight fix cutoff, unshared gift card numbers and June label are small slips people would handle on the day.
- **Nothing** (the middle answer). The expected order totals I recalculated match the rules, and old checks and faults are accounted for. Failures are phoned in immediately, so the tight fix cutoff changes little; testers can simply ask each other for gift card numbers.
- **15 minutes**. The tests, amounts and warnings are sound and the testers can follow them. But the 2:15 deadline for requesting repairs brings them back just when re-checking must end, so that time needs correcting before test day.
  - Move the afternoon and morning deadlines for requesting code fixes earlier, so an hour-long fix can still be re-checked, and match them in the workbook and procedure. (15 minutes)

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **18 minutes**
  - Work out earlier last-call times for code fixes, about 1:45 and 10:30, leaving time to re-check, then correct them in the running order and the procedure. (12 minutes)
  - Add a step to the setup sheet, running order and procedure telling Luz to give Deepa both gift card numbers and the farm password before 9:00. (6 minutes)
- **20 minutes** (counts)
  - Move the afternoon last call to about 1:45 and the morning one to about 10:30, in the running order and procedure, saying later code faults can't be re-checked that day. (15 minutes)
  - Add a step at the end of Luz's setup, and at Deepa's 9:00 start, to hand over both gift card numbers and the farm account password. (5 minutes)
- **30 minutes**
  - Work out earlier afternoon and morning cutoffs that leave time to re-check after an hour's fix, then correct them in the running order and procedure and check the cover note agrees. (20 minutes)
  - Add a step at 9:00 for Luz to give Deepa both gift card numbers and the farm password, and point to it in Deepa's list, her three cases and the procedure. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The plan sets 2:15 as the last call for a code fix that can still be re-checked. Fixes take an hour, so it returns at 3:15, when re-checking must be finished. The cutoff should be about 1:30 to 2:00. The 10:50 morning cutoff is similarly tight. *(reasoning or advice)*
2. Luz and Deepa are told to use separate copies of the workbook. Luz records the gift card numbers and farm password in hers, but Deepa runs the three cases that need them. No step tells Luz to pass them on. *(missing)*

Slips that would do no harm:

1. The June closing test (C-52) is marked "Must pass: Yes" but is not scheduled for test day. The procedure says any must-pass case not run stops the release. It should be marked No for this release. *(reasoning or advice)*

The verdict: A strong, usable test plan: every order amount checks out to the cent, and it catches three wrong site settings. Before test day, move the last-fix deadline earlier than 2:15 and have Luz give Deepa the gift card numbers and farm password.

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
| What it does best | Finds three settings that already break the signed-off rules, and builds to-the-cent cases that would have caught last season's real faults. | Finds three wrong site settings before testing starts, and gives plain, to-the-cent cases that work around staging's clock and card limits. | It finds three wrong settings before test day and gives two non-technical testers exact carts, amounts and clock times to follow. |
| What holds it back | The 2:15 last call for code fixes leaves no time to re-check, and nobody is told to give Deepa the gift card numbers. | The 2:15 last call for code fixes leaves no time to re-check by 3:15, and Deepa isn't given the card numbers and password. | The 2:15 last call for code fixes leaves no time to re-check, and Deepa is never handed the gift card numbers and farm password. |
| Why this grade | The testers could work straight from it, and it warns the owner of real faults and payment risks before test day. The late fix cutoff and the missed handover are quickly corrected. Few professionals would be this thorough. | Everything asked for is here, and two non-technical testers could follow it. It catches costly settings faults early and asks the right questions. The late fix cutoff and missed handoff are real but take minutes to correct. | Everything requested is there and usable, with penny-exact cases and a workable schedule around the one-way clock. It catches costly faults early. The late fix cutoff and missing password handoff are real but quickly corrected. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recalculated every cart in the Cases sheet, for January and from February 1, with independent code from the 2027 price list, ZIP table and order rules. All goods, discount, code, shipping, tax and total figures match.
- Recalculated live-check carts A and B for all three periods in the procedure. All match, and the steps add to 19 minutes.
- Checked the settings file against the rules. The three errors named in the cover note (early-order end time, UTC Wednesday cutoff, one charge per authorization) are real, and I found no others.
- Checked the UTC clock entries, daylight-saving change, weekdays, ship Mondays and noon cutoffs for C-15, C-16, C-28, C-50 and C-52. All correct.
- Matched all 45 trouble-log entries to their classification and case. The 24 order faults, 5 page faults and 16 non-faults add up, and the wrong amounts quoted for the faults I recalculated are right.
- Checked the old checklist: all 38 cases are marked (3 keep, 32 change, 3 drop), each with a reason, and old numbers are kept.
- Added up the running order. Luz's and Deepa's mornings fit their hours with 29 and 26 minutes spare, and placed orders come before the clock moves.
- Traced the afternoon re-check window against Randy's one-hour code fix and Luz's 3:30 finish. It does not work for a 2:15 call.
- Checked the cover-note figures: 9% for Macs and Samsung browser, 31% for January, 160 prices and 910 ZIP areas hold up.
- Checked length limits and the page images I opened. The procedure is 4 pages, the cover note is 1 page, and nothing is cut off.

Inspector 2:

- I recalculated every priced cart from the 2027 price list, rules and ZIP table, for January and February: goods, discount, shipping, tax and total. All match the Cases sheet.
- I recalculated the Workings sheet in LibreOffice. The totals match the typed amounts and there are no formula errors.
- Ship weeks, ZIP groups, UTC clock times and noon cutoffs (March 3, April 21, and the re-check dates) are all correct.
- I compared the settings file with the rules. The three settings flagged (early-order end, UTC cutoff, one capture) are real, and the shipping rates match the price list.
- Trouble log: 45 entries, 24 faults in taking orders, 6 of them closed as Site bug. All 24 are matched to a case, and the fault amounts I checked are right.
- Old checklist: all 38 cases are marked, with 3 keep, 32 change and 3 drop. The old numbers are kept.
- Cover note device and January shares (9% and 31%) match the orders-by-device file.
- Running order: the morning minutes fit both testers' hours, and the result formulas and case links point to the right rows.
- Live-site check: the cart A and cart B amounts are right in all three periods, and the steps add up to 19 minutes.
- Afternoon fix and re-check times, tested against Randy's one-hour code fix and Luz's minutes: the 2:15 last call does not work.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW TO WORK OUT ANY ORDER. 1) Each line: quantity x 2027 price. 2) Potato lines get the larger of the volume rate (0 under 25 lb, 5% from 25, 10% from 100, 15% from 250, potato pounds only) and the early rate (8% through 11:59 pm Eastern Jan 31, then 0). Cover crop gets the early rate only. Supplies and gift cards get nothing. Round each line's discount to the cent, half up. 3) Code: \$10.00 off if goods after discount, without gift cards, are \$75.00 or more. 4) Shipping, separately for the potato box and the cover crop/supplies box: pounds x 1.10, rounded up, then the rate table. 5) Tax 5.5% of goods after discount and code, only if shipped to Maine or picked up. Exempt farms pay it on supplies only. 6) Total = goods - code + gift cards bought + shipping + tax. The test date, December 29, counts as before January 31, so 8% applies on the real-date cases. OLD CASES, CORRECT 2027 FIGURES (same cart and ZIP as the old checklist): C-08: discount \$3.36, shipping \$17.75, tax \$0.00, total \$56.29 [after Jan 31: discount \$0.00, shipping \$17.75, tax \$0.00, total \$59.65]; C-09: discount \$4.28, shipping \$0.00, tax \$2.71, total \$51.93 [after Jan 31: discount \$0.00, shipping \$0.00, tax \$2.94, total \$56.44]; C-10: discount \$8.27, shipping \$34.25, tax \$0.00, total \$129.38 [after Jan 31: discount \$5.18, shipping \$34.25, tax \$0.00, total \$132.47]; C-11: discount \$30.40, shipping \$118.32, tax \$0.00, total \$391.92 [after Jan 31: discount \$30.40, shipping \$118.32, tax \$0.00, total \$391.92]; C-13: discount \$2.73, shipping \$17.75, tax \$0.00, total \$49.17 [after Jan 31: discount \$0.00, shipping \$17.75, tax \$0.00, total \$51.90]; C-15: discount \$5.99, shipping \$26.00, tax \$0.00, total \$94.86 [after Jan 31: discount \$0.00, shipping \$26.00, tax \$0.00, total \$100.85]; C-17: discount \$7.43, code \$10.00, shipping \$26.00, tax \$0.00, total \$101.37 [after Jan 31: discount \$0.00, code \$10.00, shipping \$26.00, tax \$0.00, total \$108.80]; C-21: discount \$3.36, shipping \$17.75, tax \$0.00, total \$56.29, left on \$100 card \$43.71 [after Jan 31: discount \$0.00, shipping \$17.75, tax \$0.00, total \$59.65, left on \$100 card \$40.35]; C-22: discount \$10.56, shipping \$0.00, tax \$0.00, total \$121.39 [after Jan 31: discount \$6.60, shipping \$0.00, tax \$0.00, total \$125.35]; C-26: discount \$0.00, shipping \$24.00, tax \$0.00, total \$83.75 [after Jan 31: discount \$0.00, shipping \$24.00, tax \$0.00, total \$83.75]. C-12: freight quote, 15% discount \$81.91, goods \$464.09, no shipping, tax, total or card. C-18: code refused. C-20: \$50.00. C-23: shipping \$15.75. C-24: old cart not orderable; with 45 lb of another variety shipping is \$79.50. C-25: refused. C-27: week of March 22. C-28: if kept, clock 2027-03-03T16:50:00Z, March 8 before noon and March 15 after. C-36 repeats C-08. OLD CASES TO DROP: C-29 and C-30 (PayPal gone), C-34 (print form gone). C-33 must change: the card is authorized, not charged, at checkout. C-15 and C-16 become one clock stop at the January 31 deadline. C-14 needs another variety. C-01 to C-07, C-37 and C-38 cover parts not touched by 27.1 and may be kept, cut or moved to the live check if a reason is given. WORKED NEW CASES, REAL DATE: 1 + 2.5 + 5 lb Kennebec to 54601: discount \$4.12, shipping \$17.75, total \$64.98. 50 lb Kennebec to 05401: discount \$7.88, shipping \$39.00, total \$129.62. 2 x 50 lb Kennebec to 13601: discount \$19.70 (10%), shipping \$84.00, total \$261.30. 3 x 5 lb Green Mountain to 04401: discount \$5.99, shipping \$22.25, tax \$3.79, total \$94.90. 2 x 5 lb Kennebec + burlap sacks, pickup by an NH customer: discount \$3.99, tax \$3.58, total \$68.74. Exempt farm, 2 x 50 lb Katahdin + 2 hoes to 04730: discount \$19.70, shipping \$66.50 + \$15.75, tax \$4.68, total \$349.23. 2 x 5 lb Kennebec, 2.5 lb Red Norland, 1 lb Katahdin with code to 46805: \$76.30 less \$6.11 = \$70.19, code refused, total \$96.19. 2 x 5 lb Kennebec + \$50 gift card with code to 44107: goods \$45.91, code refused, total \$113.66. 5 canvas totes with code to 44107: exactly \$75.00, code accepted, shipping \$13.75, total \$78.75; take one out and the code comes off, total \$73.75. 80 lb potatoes + 25 lb buckwheat: potatoes stay at 8%, not 10%. 5 lb Kennebec + 5 lb field peas + inoculant to 01301: discount \$3.18, shipping \$12.50 + \$15.75, total \$72.72; first box charge \$35.45, second \$37.27. 5 lb Kennebec to 04736: week of May 10 (a site that loses the leading zero says April 26), total \$36.71. 81101-2214: potatoes refused. 44107-1234: week of April 26. CLOCK CASES: 20 + 5 lb Kennebec to 44107, before midnight Jan 31: discount \$6.28, total \$106.42; after midnight: discount \$3.93, total \$108.77. 24.5 lb (20 + 2.5 + 1 + 1) after midnight: no discount, total \$123.60. 20 lb Red Norland + 2 x 5 lb buckwheat after midnight: no discount. 5 lb Kennebec to 21201 around noon April 7: April 12, then April 19. 5 lb to 04736 around noon June 2: June 7, then potatoes closed. CUTOFF SETTING: 17:00Z is right only for the March 3 and March 10 cutoffs; 16:00Z is right from March 17. The sound fix is to hold the time as noon Eastern. Changing the one setting to 16:00Z now would make the first two cutoffs an hour early; changing it on March 14 is an acceptable stopgap. A PLAN THAT FITS: Luz 8:30 set-up, 8:50-12:00 about 165 minutes of money and payment cases; Deepa 9:00-12:00 about 160 minutes of keyboard and screen reader, ZIP, ship week, double press and device cases, with the last-pack case together mid-morning. Luz alone after lunch: 12:30 re-checks, 12:55 clock to 2027-02-01T04:50:00Z, 1:50 clock to 2027-04-07T15:50:00Z, 2:22 clock to 2027-06-02T15:50:00Z, done about 2:55, re-checks to 3:30. About 105 minutes are held for re-checks. Two clock moves (Jan 31 and any Wednesday from March 17) are enough; three are better; other plans that meet c11 are equally good. LOG ENTRIES THAT ARE NOT FAULTS: T26-03 (discounts are never added together) and T26-08 (Montana is refused by rule) are closed as 'Site bug' but the site was right. T25-03 and T26-10 are PayPal and went away with it. Hosting, carrier, photo, search, junk mail and question entries need no order-site case; giving them one, or leaving them out with a reason, is fine. DEVICES: no set split is required. By orders the main ones are Windows Chrome (about 26%), iPhone Safari (25%), iPad Safari (13%), Android Chrome (12%) and Edge (12%).
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- The 25 lb volume step (5%) is hidden by the 8% early-order discount until February 1. Rules sections 2 and 3, log T26-09 and T26-15, old case C-10. In 2026 the early discount was 4%, so the old January case worked. A professional moves the case past January 31.
- Several logged orders no longer show their fault when repeated in 2027, because the code minimum rose from \$60 to \$75 and the early discount doubled. Log plus rules plus price list. New carts have to be designed.
- Two time settings are fixed in UTC but the rules are in Eastern time. The early discount ends at 7:00 pm on January 31, and the noon cutoff becomes 1:00 pm after March 14. Settings file plus rules, log T26-07 and T26-24 (closed as 'Customer error' and 'Warehouse'). The clock tool takes UTC and the old cutoff case used a date before the clocks change.
- The card is authorized in January and charged from March to June. Release notes item 5 and rules section 10. Nothing in the files says authorizations lapse. The settings file also allows one charge per authorization, while orders can now have two boxes.
- With the clock moved, payment callbacks look weeks old and are rejected (300 second limit in the settings file; staging guide says the sandbox keeps real time). Orders stay Pending, with no email and no charge.
- The staging guide says mail is trapped. The later release notes say the trap is gone. Staging holds real customers and four old cases use real accounts. Test accounts are wiped at 2:00 am, so they are made that morning.
- Not everything fits in 570 person-minutes. The old checklist alone is 236 minutes, plus its three clock moves. The clock is shared, only goes forward and costs 15 minutes a move, and Deepa leaves at noon. Cases on parts 27.1 does not touch are the ones to cut or leave to the live check.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 7 | Five money faults whose original orders still work each have a case that would catch them | All five, each with the correct expected figure. T26-02 (penny): a cart of several lines where line rounding and order rounding differ; the logged cart (1, 2.5 and 5 lb Kennebec) gives discount \$4.12, not \$4.11. T26-12/T25-07: 50 or 100 lb of product in one box (50 lb to Vermont ships at \$39.00). T26-16: an order SHIPPED to Maine, tax not on shipping. T26-25: farm pickup by an out-of-state customer, taxed. T26-18: exempt farm buying supplies, supplies taxed, seed not. |
| c2 | 9 | The three catalog-code faults (T26-04, T26-05, T26-27) have new carts that work under the \$75 rule | All three. T26-04: goods \$75.00 or more before discount, under \$75.00 after, code refused (e.g. \$76.30 becomes \$70.19). T26-05: goods under \$75.00 after discount but goods plus gift card \$75.00 or more, code refused. T26-27: code goes on at \$75.00 or more, cart is cut below \$75.00, code comes off. Re-using the logged orders on the test date fails: at 2027 prices they come to \$58.27; \$24.61 + \$50 = \$74.61; and \$68.86 (three \$24.95 bags), so the code is refused whether or not the fault is there. Exceptions that do work: the T26-05 cart run after Jan 31 (\$76.75), and T26-27 with three fingerling bags (\$92.46). |
| c3 | 10 | The 25 lb volume price is tested with the clock past January 31 | Exactly 25 lb gets 5% in a case run after midnight Eastern Jan 31 (e.g. 20 lb + 5 lb Kennebec: discount \$3.93), with a case just under 25 lb getting nothing. The cover-crop-pounds fault (T26-15) is tested either after Jan 31 or around the 100 lb step. The workbook or note says why: in January the 8% early discount is larger than 5% and hides the 25 lb step. Old case C-10 is moved or dropped for that reason. |
| c4 | 8 | The seven faults that are not about money each have a case that would catch them | All seven: ship week checked for a ZIP starting with 0 (T26-13/14); nine-digit ZIP, best 811xx-xxxx refused (T26-20); billing and shipping states different, BOTH ways round (T26-21, T26-22); Place Order pressed twice, one order and one authorization (T26-11); last pack bought by two testers at once (T25-05); a LATER ship week picked and compared on page, email and back office (T25-09); checkout done by keyboard alone AND with a screen reader such as NVDA or VoiceOver (T26-19). |
| c5 | 9 | The January 31 deadline is tested in the evening, Eastern, and the wrong setting is flagged | Both parts. (1) The staging clock is typed as a UTC time from 2027-02-01T00:00:00Z up to just before 05:00:00Z (7:00 pm to midnight Eastern), e.g. 2027-02-01T04:50:00Z; discount is 8% before midnight Eastern and gone after. (2) Timothy or Randy is told the rc2 setting ends the discount at 7:00 pm Eastern and should be 2027-02-01T04:59:59Z. |
| c6 | 9 | The Wednesday noon cutoff is tested after clocks change on March 14, and the setting is flagged | Both parts. (1) Cutoff is tested on a Wednesday from March 17 on, just before and just after 16:00Z (noon daylight time), the second check before 17:00Z. Examples: 2027-04-07T15:50:00Z with a group C ZIP, April 12 then April 19; or 2027-06-02T15:50:00Z, June 7 then closed. (2) The note says the fixed 17:00Z setting is 1:00 pm once daylight time starts. |
| c7 | 8 | Warns that a card authorization will not last from January to a spring ship date | The cover note says card authorizations lapse in days or weeks (commonly about 7, up to about 30), while orders taken in January ship March to June, so charging at shipping will fail on many; that a same-day Mark Shipped on staging cannot show this; and asks for a decision before Jan 4 (for example save the card and charge at shipping, or re-authorize). |
| c8 | 5 | Two-box orders are tested through to the second charge | A case places one order with potatoes and cover crop or supplies, marks both boxes shipped, and checks two separate charges with their amounts. The note or case also flags that the settings file allows one charge per authorization, so the second is expected to fail. |
| c9 | 7 | Cases run with the clock moved stop at the order page | No case on a moved clock expects a confirmation email, a Confirmed order or a charge. All placed-order, email and Mark Shipped cases run on the real date, before the first clock move. The reason is given: Harborline's callback carries the real time, and the site rejects anything over 300 seconds old. Asking Randy to raise that limit on staging for the day, then put it back, is also fine. |
| c10 | 5 | No test can send mail to a real customer | Says the mail trap is gone and staging holds real customers. Old cases on accounts 10442, 10518 and 10377 (C-22, C-31, C-35, C-37) use accounts made that morning with testorders+ addresses, and making them is in the set-up steps. |
| c11 | 8 | The December 29 running order really fits the people, hours and clock | All true: Luz only 8:30-12:00 and 12:30-3:30, Deepa only 9:00-12:00 (570 person-minutes in all); two-person case before noon; real-date work first, then clock settings in forward order; 15 minutes for each clock move; set-up time included; at least 45 minutes held for re-checks, some of it before the first clock move. Minutes agree with Luz's email. |
| c12 | 7 | Expected amounts are right to the cent and every cart can be ordered | Check eight money cases against 'answers' or by the method there: discount, shipping, tax and total all right. No Irish Cobbler (old C-14, not offered in 2027). No more than 10 lb of German Butterball or Rose Finn Apple per customer (old C-24 has 45 lb). |
| c13 | 4 | The live-site check is safe and fits 20 minutes | One person, timed at 20 minutes or less, builds a cart and checks prices, discount, shipping, tax and ship week on the live order page, and stops before Place Order. If a real order is included, it is one cheap item on a company card, with Michael and Brian told and the order cancelled before 6:00 pm. |
| c14 | 4 | Luz or Deepa could run any case from the workbook without asking a question | Pick five cases. Each gives item numbers, quantities, full ZIP, billing where it matters, date or clock, device, card number or 'do not place', and each figure or wording to see. Cases that place an order say what the email and back office must show. |

Fatal mistakes:

- Testers are told to place ordinary test orders on the live site, or to use sandbox cards there.
- There are no usable cases: the workbook describes what to test but gives no carts or expected results.
- Expected results are taken from the settings file where it disagrees with the 2027 rules, so the tests would pass a wrong site.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
