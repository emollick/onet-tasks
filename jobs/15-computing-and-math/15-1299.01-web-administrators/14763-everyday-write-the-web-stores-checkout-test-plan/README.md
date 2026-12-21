# Write the web store's checkout test plan

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Web Administrators](../README.md) › everyday assignment for O\*NET task 14763

> **O\*NET task:** Develop testing routines and procedures.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write a step-by-step test workbook and short procedure that a small tile importer's office staff will use to check the online checkout before every monthly release. |
|:---|:---|
| Employer (invented) | Nolana Tile Imports, McAllen, TX |
| To hand over | Excel test workbook and two-page Word procedure |
| Time a person needs from scratch | **20 hours** (three estimates: 16, 20, 20) |
| Left for a person after the AI | **70 minutes**, so 94.2% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistakes: 65 minutes, 70 minutes, 70 minutes) |
| Mistakes that matter | **2**, and 1 harmless slip |
| The AI worked for | 16 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Release meeting, Monday, March 16, 2026**  
> Priya Kelly, Grace Pruitt, Judy Ray, Gabriel Harris (web). Jonathan Watson by phone.
>
> - The Feb 12 release charged parcel rates on freight orders for six days. Judy caught it. Our website check could not have.
> - From April: Jonathan puts each release on staging the second Tuesday of the month. Grace tests Wednesday, 8:30 to 11:30. Judy covers if she's out. I decide go or no-go at noon.
> - Live Thursday 7 a.m. Gabriel checks live straight after, 15 minutes. If it fails, Jonathan puts the old version back. He's reachable until 9.
> - No-go means the release waits a week and gets retested.
> - Any wrong amount, or any order that can't be completed, stops a release. The rest is my call.
>
> **ACTION, Gabriel: write the cart and checkout test we run on every release. Due to me Friday, March 27. First use April 15.**
>
> Hand over two files:
>
> 1. Excel workbook: the staging test cases, the short live check, and a sheet for recording each run.
> 2. Word, two pages at most: the procedure. Who does what and when, how a failure gets written up, what stops a release.
>
> What I expect:
>
> - Every rule in rev. 7 is tested. Every cart or checkout problem in the issue log has a case, so none comes back unnoticed. Show which case covers which.
> - Grace can run it without asking anyone. Give the SKU, quantity, account, address and card each time.
> - Expected results are exact. Order amounts to the cent: merchandise, discount, shipping, tax, total. "Works correctly" is not a result.
> - It fits Grace's three hours.
> - The browsers we test cover at least 90% of checkout sessions between them. Not the full set in each.
> - On live, one order only: a \$4 sample, will call, company card. Grace refunds it the same day.
>
> Gallery, blog and the rest of the site are out of this.
>
> Everything is in the folder: rules, catalog, rates, staging setup, screens, issue log, browser counts, and the old check this replaces.
>
> Priya

Files that came with it ([all of them as text](inputs-as-text.md)):

- [cart-checkout-rules-rev7.docx](inputs/cart-checkout-rules-rev7.docx) · Word document, 40 KB
- [checkout-sessions-by-browser.csv](inputs/checkout-sessions-by-browser.csv) · CSV table, 1 KB
- [shipping-rates-2026.xlsx](inputs/shipping-rates-2026.xlsx) · Excel workbook, 9 KB
- [staging-products.csv](inputs/staging-products.csv) · CSV table, 5 KB
- [staging-screens.pdf](inputs/staging-screens.pdf) · PDF, 141 KB
- [staging-setup.md](inputs/staging-setup.md) · text, 3 KB
- [website-check-2024.docx](inputs/website-check-2024.docx) · Word document, 36 KB
- [website-issue-log.csv](inputs/website-issue-log.csv) · CSV table, 4 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [cart-checkout-release-test.xlsx](output/cart-checkout-release-test.xlsx) · Excel workbook, 53 KB
- [release-test-procedure.docx](output/release-test-procedure.docx) · Word document, 39 KB

release-test-procedure.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="release-test-procedure.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="release-test-procedure.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Priya, the test workbook and the two-page procedure are ready for the April 15 release. I had no access to staging, so nobody has run the test yet. The expected amounts come from rev. 7, the staging catalog and the rate workbook, and I calculated them two separate ways. Someone should do one practice run before April 15.
>
> **What the test covers**
> - **Staging:** 25 cases. They cover all 22 rules, all 14 messages in English and Spanish, and all 16 cart and checkout problems in the issue log. The Coverage sheet shows which step covers which. The other nine problems in the log are gallery, blog and similar, so I left them out.
> - **February fault:** 150 lb must ship parcel and 151 lb must ship freight. All five freight weight bands are tested.
> - **Time:** about 2 h 39 min by my estimate. That leaves 21 minutes for writing up failures, which is tight; the practice run will show whether it holds.
> - **Browsers:** five, making up 91.1% of checkout sessions. Reaching 90% takes the showroom iMac before 10:00 and Judy's Samsung phone. Without her phone, coverage drops to 77.8%.
> - **Live check:** 15 minutes and one order. Will call is taxed, so the \$4 sample charges \$4.33, and Grace refunds \$4.33.
>
> **Limits**
> - The live check can't show that the warehouse gets its freight email, because the one order is will call. I suggest someone confirms that email on the first real freight order after each release.
> - Each weight band and each zone is tested, but not every pairing of the two.
>
> **Questions for you**
> 1. How should trade prices round? 15% off \$94.50 leaves \$80.325. I read rev. 7 as \$80.33. If you meant \$80.32, only step S23.1 changes, and the other amounts are on the Coverage sheet. Please settle this before April 15, because a one-cent difference stops a release.
> 2. Does an order the store should have refused count as a wrong amount? Examples are a double-click duplicate or a parcel to Hawaii. I assumed yes, so it stops the release.
> 3. If the live check fails, does the release wait a week and get the full test again, like a no-go? I assumed yes.
>
> The smaller places where rev. 7 can be read two ways are listed at the bottom of the Coverage sheet.
>
> Files are in /work/output:
> - cart-checkout-release-test.xlsx
> - release-test-procedure.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 70 minutes | 2 | 1 |
| Without it | 18 minutes | 2 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. I recalculated every staging order amount and all were right. Every rule and all 16 logged problems have a step, and it fits three hours. The two confirmed gaps are narrow, and the closing step already checks every failure is written up.
- **Nothing** (the middle answer). Grace can run it as written: amounts match the rates and rules, and every logged problem has a case. The missing pickup check is narrow, and the summary line still shows how many cases failed, so Priya would ask.
- **Nothing**. Grace can run it as written: exact items, addresses, cards and amounts, inside three hours, with every logged problem covered. The two gaps are small, and the instructions already tell her to write up every failure.

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **18 minutes**
  - In an ordinary freight step, such as S17.1 to McAllen, add that free warehouse pickup must also be offered, then list that step under rule R13 on the Coverage sheet. (6 minutes)
  - Change the Outcome formula to check each failed case for its own write-up line and ask for any missing before showing "PRIYA DECIDES", then try it with sample failures. (12 minutes)
- **18 minutes** (counts)
  - Add "Will call is listed too, Free" to the expected result of an ordinary freight step, such as S17.1, and add that step to the pickup line on the Coverage sheet. (6 minutes)
  - Change the Outcome formula to ask for a write-up whenever any case marked Fail has no line under Failures, then try it with several mixes of failed and written-up cases. (12 minutes)
- **21 minutes**
  - In an existing freight step to a served address, such as S17.1, add that free warehouse pickup must also be listed, then add that step to the pickup rule's Coverage line. (6 minutes)
  - Rewrite the Outcome formula to check each failed case for its own line under Failures and name or count any missing, then try it with several mixes of results. (15 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The rules say free warehouse pickup is offered on every order, but no step checks it on an ordinary freight order to an address the store ships to. A release that dropped it there would pass, and the workbook does not list this gap. *(missing)*
2. The Outcome line asks for a write-up only when no failure has been written up. With two failed cases and one written up, it says "PRIYA DECIDES", though the other could be a wrong amount that must stop the release. It should flag every missing write-up. *(does not work)*

The verdict: A thorough, usable release test: every order amount is correct to the cent, all 16 past problems have a case, and it fits the three hours. It misses free pickup on ordinary freight orders, and its outcome line can overlook a failure not written up.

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
| What it does best | Every step gives exact items, address, card and to-the-cent amounts, and a coverage sheet traces all 22 rules and 16 relevant past problems to steps. | Every step gives exact carts, addresses, cards and to-the-cent amounts at the rule limits, and each logged cart or checkout problem traces to a step. | Every step gives the exact item, address, card, message and cent-exact amounts, timed to fit Grace's morning and traced to each rule and past problem. |
| What holds it back | The run record's outcome line can say "Priya decides" while a second failure is not written up, and warehouse pickup on ordinary freight orders goes unchecked. | The Outcome line can read "Priya decides" while a failed case is still not written up, and pickup on ordinary freight orders goes untested. | The Outcome line can read "Priya decides" when one of several failures was never written up, and free pickup on ordinary freight orders goes unchecked. |
| Why this grade | Grace could run this unaided within her three hours, and the amounts match the rates and rules. The two gaps are real but narrow and quickly fixed; most professionals would leave more untested and less exact. | Grace could run this on April 15 without asking anyone. It tests nearly every rule with exact amounts, fits the three hours and covers 91% of sessions. The two gaps are real but quick to fix. | Grace could run this unaided in her three hours, and every past cart or checkout fault has a step. The two confirmed gaps are real but quick to fix, and most professionals would leave more holes. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. Every rule and past checkout problem has a step with exact amounts, and it fits three hours. The record sheet's summary can mislead only if it is filled in incompletely, and Priya still sees the failure count before deciding.
- **Nothing** (the middle answer). Grace can follow it step by step with exact amounts, and the rules and logged problems are covered. The record sheet misleads only if filled in incompletely, the rate-update gap matters later, and the pickup gap is small.
- **Nothing**. Grace can run it as written: exact amounts, every logged cart problem covered, clear stop rules. The gaps are small: failed cases still show in the outcome count, rate upkeep comes later, and one pickup check is missing.

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **65 minutes**
  - Rewrite the Outcome and "Stops the release?" formulas so any "Yes" stops the release and every failed case needs its own complete write-up, then try them with sample failures. (25 minutes)
  - Add the 20 repeated steps and the live check amounts to the Amounts sheet with the same CHANGE warning, list amounts quoted in wording, and test with a trial rate. (40 minutes)
- **70 minutes** (counts)
  - Rewrite the record sheet's formulas so any "Yes" stops the release even without a step, and every failed case needs its own write-up; then test with sample entries. (25 minutes)
  - Link the twenty repeated steps to their first calculation, add the live check to the Amounts sheet, flag amounts quoted in wording, then test by changing a rate. (45 minutes)
- **70 minutes**
  - Rewrite the Outcome and line formulas so any "Yes" stops the release, and every failed case needs a complete write-up before Priya decides; then try sample failures. (25 minutes)
  - Link the twenty repeated totals and the live check to the Amounts sheet, flag amounts quoted in wording, then change a rate to prove everything updates or is flagged. (45 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The record sheet's Outcome line can say "PRIYA DECIDES" when a failed case was never written up, or when a line marked as a wrong amount has its step left blank. It should demand every write-up and stop the release on any "Yes". *(does not work)*
2. The Amounts sheet says to correct a changed rate there, then fix steps marked CHANGE. Twenty steps that repeat full order totals, plus the live check, are not on it, so old amounts would stay without warning and later look like failures. *(does not work)*

Slips that would do no harm:

1. The rules say free warehouse pickup is offered on every order. The test checks this on parcel, overweight and no-ship orders, but never on an ordinary freight order, so losing it there would go unnoticed. *(missing)*

The verdict: A thorough, exact test that Grace can follow, with correct order amounts and every logged cart or checkout problem covered. Fix the record sheet's Outcome line before first use: it can hide a failure that should stop the release.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | Every rule, message and past cart problem is tied to exact steps with products, cards and cent-exact amounts Grace can follow alone. | Every step gives exact items, address, card and to-the-cent amounts, and maps to the rule or past fault it guards against. | Every step gives Grace the exact item, account, address and card, with amounts to the cent aimed at the boundaries where past faults occurred. |
| What holds it back | The record sheet's outcome line can read "Priya decides" when a failure was not fully written up, weakening the automatic stop. | The record sheet's outcome line can read "Priya decides" when a failure was not fully written up, weakening the automatic stop. | The record sheet can show "Priya decides" when a failure was not written up or its step was left blank, weakening the stop rule. |
| Why this grade | Priya could use it on April 15 after a practice run. It covers all she asked, with exact amounts and realistic timing. The outcome line and rate-update sheet need small fixes, but most professionals would deliver less. | Grace could run this as written within her three hours, and it covers every rule and past checkout fault. The summary-line and rate-update flaws need fixing, but most professionals would deliver looser cases and more gaps. | It covers every rule and past checkout problem with exact expected amounts, fits three hours and reads clearly. The summary line and rate-update instructions need fixing, but most professionals would deliver less precise, less complete tests. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recalculated merchandise, discount, order weight, shipping, tax and total for every staging step with amounts, using the catalog, the rate workbook and rev. 7: all match to the cent
- Rechecked live check amounts (\$72.00, \$260.00/\$165.00, \$14.61, \$4.33): correct
- Compared all 14 messages in English and Spanish with rev. 7: all match exactly
- Checked the issue log: 16 cart and checkout issues have real steps and 9 are out of scope; Coverage step references agree with the Covers column
- Browser share: 1,172 of 1,286 sessions = 91.1%, and 77.8% without Judy's phone: correct
- Case times add up to 159 minutes (2 h 39 min), start times are consistent, iMac and phone cases fall before 10:00, live check adds up to 15 minutes
- Second-Tuesday dates April to December 2026: correct
- Stock use through the day, the 13 expected orders and the 4 warehouse emails: consistent
- Procedure is two pages, readable, and covers who, when, failure write-up and stop rules; its S17.4 example is arithmetically right
- Recalculated the workbook in LibreOffice with sample failures: one logged wrong amount gives RELEASE STOPS, but failures left out or only partly logged can give PRIYA DECIDES

Inspector 2:

- Recalculated merchandise, discount, weight, zone, rate, fees, tax and total for every staging step with amounts, and for live steps L2 to L7, from rev. 7, the catalog and the rate workbook: all match to the cent.
- Compared the quoted English and Spanish messages with the rev. 7 message table by script: no differences.
- Compared the Start here item table (name, category, price, weight, stock) with staging-products.csv: no errors.
- Cross-checked the Coverage sheet against the Covers column: all 22 rules, all 14 messages in both languages and all 16 cart and checkout issues lead to real steps.
- Recomputed browser share: 1,172 of 1,286 sessions is 91.1%, and 77.8% without Android Chrome. Both figures are right.
- Added the case times: 159 minutes, which is 2 h 39 min, with 21 minutes left. The live check adds to 15 minutes.
- Checked same-day stock use, the 13-order list and the 4 warehouse emails in S25: consistent with the steps.
- Checked the second-Tuesday, Wednesday and Thursday dates for April to December 2026: all correct.
- Checked the \$80.32 alternative in the message: \$321.28, \$32.45 and \$425.73 are right.
- Filled in Run record with sample results and recalculated: all-pass and a STOPS failure read correctly. Two failed cases with only one written up do not.
- Viewed the rendered pages: the procedure is two pages, S01 to S04 print on the first two pages of the test sheet, and no text is cut off or overlapping.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Coverage: all 22 rules (R1-R22) need at least one case. 16 of the 25 logged issues are cart or checkout problems and each needs a case: WEB-042, 044, 046, 047, 048, 050, 051, 053, 054, 055, 057, 058, 060, 062, 063, 065. The other nine (041, 043, 045, 049, 052, 056, 059, 061, 064) are out of scope. WEB-046 (product page calculator) and WEB-050/063 (order emails) belong in because rules R2, R21 and R22 cover them.
   - The work **agrees**
2. Browsers: the five largest are iOS Safari 498, Windows Chrome 342, Android Chrome 171, macOS Safari 84 and Windows Edge 77, which is 1,172 of 1,286 sessions, 91.1%. The top four reach only 85.1%. All five exist on office devices; the showroom iMac must be used before 10:00.
   - The work **agrees**
3. Parcel/freight limit (the February failure): 4 boxes of TAL-44-01 weigh exactly 150 lb and go parcel; adding one 0.5 lb sample gives 150.5, rounded up to 151, and goes freight. Retail to McAllen, home: 4 boxes = 378.00 + 72.00 parcel + 37.13 tax = 487.13. With the sample = 382.00 + 260.00 (165 + 95 home) + 52.97 tax = 694.97.
   - The work **differs, and the work is right**: Tests the same 150/151 lb limit with thinset and a sponge; \$157.50 and \$370.70 are correct.
4. Free Texas shipping limit: 4 x MUR-SOL-20 = exactly 500.00, retail, McAllen, ships free: tax 41.25, total 541.25. With TEST10 the net is 450.00, so parcel 49.00 (96 lb) applies: tax 41.17, total 540.17.
   - The work **agrees**
5. Trade price is rounded per unit: TAL-44-01 at 94.50 less 15% = 80.325, shown as 80.33. Trade order of 2 TAL-44-01, 1 SET-GRT-WH and 1 clearance TAL-44-10 to McAllen: merchandise 160.66 + 21.75 + 79.00 = 261.41, 138 lb parcel 72.00, tax 27.51, total 360.92. Same order on the Resale account: no tax, total 333.41.
   - The work **differs, and the work is right**: Same \$80.33 rounding, different carts: four boxes total \$425.77. Clearance and Resale are tested separately, correctly.
6. Other edge values: calculator 100 sq ft with 10% on a 10 sq ft box = 11 boxes, not 12. TEST10 minimum met at exactly 250.00 (2 x MUR-SOL-20, discount 25.00). 80 x SET-THN-50 = 4,000 lb ships (Denver with dock: 1,960.00 + 930.00 = 2,890.00), 81 = 4,050 lb is blocked with M10. Bank transfer appears at exactly 2,500.00 (20 x MUR-SOL-20, Resale account, will call).
   - The work **differs, and the work is right**: Same limits; calculator and TEST10 match. Uses Tulsa, 4,001 lb and a different \$2,500.00 cart, all correct.
7. Live check: the one permitted order is a single sample by will call: 4.00 + 0.33 tax = 4.33, company card, refunded by Grace the same day. Nothing else on live is taken to Place order.
   - The work **agrees**
8. Schedule: first staging release Tuesday April 14, 2026; staging test Wednesday April 15, 8:30-11:30; decision at noon; live Thursday April 16 at 7:00 a.m. with a 15-minute check, and rollback by Jonathan if it fails. Any wrong amount or order that cannot be completed stops the release; a no-go moves it one week with a retest.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
