# Write the online storage payment test script

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Software Quality Assurance Analysts and Testers](../README.md) › everyday assignment for O\*NET task 14638

> **O\*NET task:** Design test plans, scenarios, scripts, or procedures.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write a ready-to-run test script, with exact expected amounts, for a new screen where customers pay air cargo storage charges and get a release number. |
|:---|:---|
| Employer (invented) | Coral Gate Cargo Terminals, Inc., Miami, FL |
| To hand over | Excel test script workbook |
| Time a person needs from scratch | **16 hours** (three estimates: 16, 16, 18) |
| Left for a person after the AI | **13 minutes**, so 98.6% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistakes: 11 minutes, 13 minutes, 14 minutes) |
| Mistakes that matter | **2**, and 1 harmless slip |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Rebecca Olson, QA Lead  
> **To:** Janice Reyes  
> **Date:** Wednesday, September 9, 2026  
> **Subject:** Test script for online storage payment (FS-212)
>
> Hi Janice,
>
> I hope you had a lovely Labor Day. Mary signed off the spec for online storage payment and release last week, and I'd love for you to write the test script for it.
>
> Dylan Lopez and Leilani Contreras are coming over from the import counter to run it on Wednesday the 16th. They know cargo inside out, but they have never seen this screen or the spec, so they need to be able to work straight from your steps and check the dollar amounts against what you've written. They'll each have about five hours, working side by side in QA2. At our usual ten minutes a case that is 60 cases at the very most, and I'd be happy with fewer. Please split the cases between the two of them so they don't trip over each other's shipments.
>
> Please use our QT-03 template and fill in the cover, the cases and the traceability sheet. One Excel workbook is all I need, named TS-212. This is for the 4.6 build only, and only what the spec has in scope.
>
> Here is what you have:
>
> - The spec, FS-212 v1.3
> - Mary's answers to Cheyenne's four questions, which count as part of the spec
> - Tariff No. 14, for the rates and holidays
> - The QA2 test data. Joshua has loaded everything in it, and that is the set we'll run with
> - The blank template, with a few cases from TS-198 to show the style
>
> If you can get it to me by end of day Friday, I'll go through it with Mary and Joshua on Monday morning, and that leaves Tuesday for any changes.
>
> Thank you so much, Janice. Customers have been asking for this one for a long time, and I'm really glad it's in your hands.
>
> Warmly,  
> Rebecca

Files that came with it ([all of them as text](inputs-as-text.md)):

- [FS-212\_Online\_Storage\_and\_Release\_v1.3.docx](inputs/FS-212_Online_Storage_and_Release_v1.3.docx) · Word document, 182 KB
- [Import\_Terminal\_Tariff\_No\_14.pdf](inputs/Import_Terminal_Tariff_No_14.pdf) · PDF, 5 KB
- [QA2\_Test\_Data\_FS-212.xlsx](inputs/QA2_Test_Data_FS-212.xlsx) · Excel workbook, 12 KB
- [QT-03\_Test\_Script\_Template.xlsx](inputs/QT-03_Test_Script_Template.xlsx) · Excel workbook, 12 KB
- [RE\_FS-212\_four\_small\_questions.eml](inputs/RE_FS-212_four_small_questions.eml) · email, 2 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [TS-212.xlsx](output/TS-212.xlsx) · Excel workbook, 21 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Rebecca,
>
> The TS-212 test script is ready for your Monday review. It has 56 cases, 28 for each tester, which is about 4 h 40 min each at ten minutes a case. I haven't run any of it in QA2. I worked out every dollar amount from the spec and Tariff No. 14, then checked them all with a second, separate calculation.
>
> **How the cases are split**
> - Dylan has all the Aventura shipments. Leilani has Las Olas, Redland Blooms and Doral Avionics.
> - They share no shipments and no credit, so neither can affect the other's results.
> - Payments stay in place until the 2:00 AM reset, so the cases need to be run top to bottom.
> - If time runs short, drop 25 to 28 for Dylan and 54 and 55 for Leilani first.
>
> **Not covered, because the QA2 data doesn't allow it**
> - **Opening on the next open day when today is closed (R13):** QA2 is fixed at Friday 9 October, which is an open day. Testing this needs Joshua to set the date to a Sunday or holiday in a separate run.
> - **Smaller gaps:** QA2 has no shipment that is both short of pieces and on the old tariff, and no dangerous goods available at 6:00 PM or later. Both are noted on the traceability sheet.
>
> **Questions for Mary and Joshua on Monday**
> 1. What message appears after the customer clicks Update release? Mary's answer doesn't say, so case 21 asks Dylan to write down what he sees.
> 2. When a customer is already paid through the chosen date, what do the total and the button show? The spec says only that nothing is due, so cases 14 and 46 check only the message, the status and the release number.
> 3. Does the release number use QA2's date? I assumed so and wrote CG261009-. If it uses the real date, every case that shows a new release number needs changing.
> 4. Is the air waybill box on the first screen after sign-in? The spec doesn't say, and Dylan and Leilani will need to find it.
>
> I left "Reviewed by" blank for you, and dated the script Friday, September 11. The cover lists small display differences, such as "09" for "9", that the testers should not mark as a fail. Please change that list if you want to be stricter.
>
> The workbook is `output/TS-212.xlsx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 13 minutes | 2 | 1 |
| Without it | 12 minutes | 1 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **10 minutes**. The steps are clear, the dollar amounts agree with the spec and tariff, and the testers can work from it. One basic payment rule is marked as covered but is never checked for customers with active credit.
  - Add a check that a customer with an active credit account is also offered card payment, and update the coverage sheet and any case counts to match. (10 minutes)
- **12 minutes** (counts). The dollar amounts and dates I recalculated are right, and newcomers can follow the steps. But nothing checks that customers with active credit can pay by card, while the coverage sheet implies it is tested.
  - Add a test that a customer with an active credit account can pay by card, then update the coverage sheet, case numbers and case counts to match. (12 minutes)
- **12 minutes**. Every dollar amount and free-day date I recalculated is right, and newcomers can follow the steps. But card payment by credit-account customers is marked as covered when nothing checks it. The combined cases can stay.
  - Add a check that a customer with an active credit account can also pay by card, and update the coverage sheet and case count to match. (12 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The spec says every company can pay by card, but no case checks this for a customer with an active credit account. The coverage sheet shows the rule as covered and mentions no gap, so a fault there would go unnoticed. *(missing)*

Slips that would do no harm:

1. Two cases check several things at once, though the template says one case checks one thing. TS-212-08 tests the day 6 rate and the instant update; TS-212-21 tests the skipped payment screen, new release number and email. They should be split. *(layout or craft)*

The verdict: A strong script that newcomers can follow: the dollar amounts, dates and messages are right, and the two testers' shipments are kept apart. Its one real gap is that nothing checks card payment for customers with an active credit account.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | about the same |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | Every case gives newcomers exact clicks, shipments and correct dollar amounts, with sharp tests right at the minimums, cut-off times and credit limit. | Exact dollar amounts and messages on well-chosen boundary shipments, with steps that counter staff new to the screen can follow unaided. | Exact dollar amounts, dates and messages, with the working shown, let two testers new to the screen run every case straight from the page. |
| What holds it back | No case checks that a customer with an active credit account is also offered card payment, and the coverage sheet does not admit the gap. | No case checks that a customer with an active credit account can also pay by card, and the traceability sheet doesn't admit it. | No case checks that a customer with an active credit account can also pay by card, and the coverage sheet does not admit it. |
| Why this grade | Two testers new to the screen could run it as written, in time and without disturbing each other's shipments. Amounts are right and most gaps are declared. The one missed check needs only an added line. | The script is ready to run: 56 cases split by company, exact expected amounts, sound ordering and mostly honest coverage notes. One missed card-payment check is a quick fix at Monday's review; most professionals would leave more gaps. | The amounts I rechecked were right, limits are tested on both sides, the testers are kept apart, and 56 cases fit the day. The missed card check is a real gap, but one added line fixes it at Monday's review. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. I recalculated the dollar amounts and free days, and all match the spec and tariff. Steps are clear for newcomers, the testers' shipments are separate, and the count fits the day. The remaining gaps are small and wouldn't stop the run.
- **Nothing** (the middle answer). The dollar amounts and dates I checked are right, the steps suit newcomers, and the two testers' shipments are kept apart. The gaps are small: a wrongly reduced credit would still surface as a blocked case and be looked into.
- **Nothing**. Every dollar total and free-time date I recalculated matched. The steps are clear for newcomers, the split keeps testers apart, and gaps are mostly declared. The few thin checks are ordinary and would not stop Wednesday's run.

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **11 minutes**
  - In cases 16 and 34, have the tester read all the ways to pay and expect Card to be offered too, then update the coverage sheet note. (5 minutes)
  - Add a step to case 34 that reopens the payment screen and expects credit still at \$460.34, and change case 35 so a moved balance is recorded as a failure. (6 minutes)
- **13 minutes** (counts)
  - In cases 16 and 34, have the tester check that Card is offered alongside Charge to account, and update the coverage sheet's note for that rule. (6 minutes)
  - In case 34, add a step reopening payment after the refusal to confirm credit is still \$460.34, failing it if not, and reword case 35's Blocked instruction to match. (7 minutes)
- **14 minutes**
  - In cases 16 and 34, have the tester check that Card is offered alongside Charge to account, add it to the expected results, and update the coverage sheet note. (7 minutes)
  - In case 34, add a step reopening the payment screen after the refusal, expecting credit still \$460.34, and reword case 35's set-up so a changed balance fails case 34. (7 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The spec says every company can pay by card, but no case checks this for the two companies with active credit accounts. The coverage sheet marks the rule as covered, so a missing card option for those customers would go unnoticed. *(missing)*
2. After an account charge is refused, case 34 never checks that the available credit is unchanged. Case 35 then says to mark itself Blocked if the credit has moved, so a wrongly reduced balance would not be recorded as a failure. *(reasoning or advice)*

Slips that would do no harm:

1. Case 08 tests two things at once: the higher storage rate from day six, and the quote updating as soon as the date changes. The team's template rules say a step that can fail for two reasons should be two cases. *(layout or craft)*

The verdict: A clear, well-ordered test script that newcomers can follow, with every dollar amount and date correct. It misses two payment checks: that credit-account customers can also pay by card, and that a refused account charge leaves their credit untouched.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | Every storage quote I recalculated is right to the cent, and cases sit exactly on the limits where billing errors hide. | Testers who have never seen the spec can follow exact clicks and check exact dollar amounts, including cases set right at the minimums, maximums and cut-off times. | Every dollar amount and free-time date I recalculated was right, and the cases sit exactly on the boundaries where billing errors hide. |
| What holds it back | It never checks that customers with active credit accounts are offered card payment, yet marks that rule as covered. | It never checks that companies with active credit can also pay by card, yet the traceability sheet shows that rule as covered. | It marks the pay-by-card rule as covered without checking that card is offered to the two companies with active credit accounts. |
| Why this grade | Two newcomers could run it straight from the steps, with correct dollar amounts, no shared shipments and honest notes on gaps. Two missed payment checks are real but quick to add at Monday's review. | The script is ready to run, fits the testers' hours, keeps their shipments apart and gives exact expected amounts. Its two missed checks matter, but each needs only a line added at Monday's review. | Newcomers could run it straight away: correct amounts, plain steps, a clean split between testers and honest notes on gaps. Two missed checks around credit accounts matter, but each is a one-line fix at Monday's review. |

<details>
<summary>1 report that did not hold when checked</summary>

- The message suggests dropping TS-212-25 to 28 first without saying what is lost. That removes the only visible check that a gross weight is rounded up to the next half kilogram (R10), and the only wrong-check-digit case (R1).
  - Dropped: Facts are right, but these are Medium cases placed last and offered only as a fallback. Traceability shows what each covers. Reasonable triage.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed chargeable weight, last free day, storage days, daily charges, service charge and totals for every loaded shipment in code. Every dollar amount and last free day in the 56 cases matched.
- Checked the AWB check digits, including 230-44187065 (valid, not loaded), 001-74432681 (wrong check digit), and the 10-digit and 12-digit entries. All correct.
- Compared the quoted messages M1 to M10 and the screen labels with FS-212 section 6 and Figures 1 and 2. They match.
- Checked flights, pieces, weights, available times, holds, release numbers, sign-ins, cards and credit against the QA2 workbook. No errors.
- Walked the run order for each tester. There are no shared shipments or credit, and the credit sequence (\$10,000.00 to \$8,983.60; \$460.34 one cent over, then equal) works.
- Checked the calendar for 9 to 16 Oct 2026 and Mary's four answers. Expected results agree with them.
- Checked the template rules: IDs, priorities, blank tester columns, and the example and instruction sheets deleted. All fine except the one-check-per-case rule.
- Checked the traceability sheet against the cases. All of R1 to R22 and Q1 to Q4 are listed, but the R16 coverage of card payment for an Active-credit company is not actually there.
- Checked the stated data gaps (no shipment both short and on the old tariff, no DGR at or after 6:00 PM, no closed-day start). All true of the QA2 data.
- Looked at sample page images and row heights. No clipped or overlapping text found.

Inspector 2:

- Recalculated the last free day, storage days, chargeable weight, daily rates and minimums, service charge and total for every case in code from FS-212 and Tariff No. 14: all expected amounts and dates match
- Compared the AWB, weights, available times, company, sign-ins, cards and credit in each case with the QA2 data: no mismatches
- Checked the check digits of the valid, invalid, not-on-file, 10-digit and 12-digit AWB numbers: all behave as the cases say
- Compared messages M1 to M10, field labels and button names with the spec and both sample screens: all match
- Checked the order of payments and credit (TS-212-16 then 17, 34 then 35, 51 then 52, 42 then 43 to 45) and the split between testers: no shared paid shipments or credit, 28 cases each, 56 in total
- Compared the Req. ref column with the Traceability sheet: the case lists agree, but the R16 note claims more than the cases check
- Checked the template rules: example and house-rules sheets removed, tester columns empty, dropdowns kept, IDs in the right format
- Checked the stated gaps in the data (no short-of-pieces shipment on the old tariff, no dangerous goods at 6:00 PM or later, fixed open business date): all true
- Looked at page images of the cover, cases and traceability sheets: readable, nothing missing

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. The only selectable pickup dates in QA2 (fixed at Fri Oct 9, 2026) are Oct 9, 10, 13, 14, 15 and 16. Sun Oct 11 and Columbus Day Mon Oct 12 are greyed out. R13's fallback when today is not selectable cannot be run on this date, so it belongs in the traceability notes.
   - The work **agrees**
2. 6:00 PM cut-off, same cargo at 412.0 kg: available 5:59 PM, 865-31244194 pickup Oct 9: 1 storage day, total \$155.64 (last free day Thu Oct 8); available 6:00 PM, 865-46946200 pickup Oct 9: 0 storage days, total \$65.00 (last free day Fri Oct 9, import service charge minimum only).
   - The work **agrees**
3. Day 5 to day 6 step: 045-58695615 pickup Oct 9: 5 storage days, total \$2,212.44 (PER 1,236.0 kg at \$420.24 a day); 045-58695615 pickup Oct 10: 6 storage days, total \$2,805.72 (adds one day at \$593.28). For GEN: 369-22644160 pickup Oct 13: 5 storage days, total \$290.50; 369-22644160 pickup Oct 14: 6 storage days, total \$358.15.
   - The work **agrees**
4. Holiday in free time: 001-55976012 (GEN, available Thu Oct 8 11:20 AM) has last free day Tue Oct 13, as the weekend and Columbus Day are skipped. 001-55976012 pickup Oct 13: 0 storage days, total \$65.00; 001-55976012 pickup Oct 14: 1 storage day, total \$219.33.
   - The work **agrees**
5. Minimums and maximum: GEN daily minimum \$45.00 applies at 204.5 kg (729-62231234) but not at 205.0 kg (\$45.10, 369-22644160). Import service charge is \$65.00 at 722.0 kg, \$65.03 at 722.5 kg, \$324.99 at 3,611.0 kg and capped at \$325.00 at 3,611.5 kg.
   - The work **agrees**
6. Account credit limit, BRK-1077 with \$460.34 available: 230-21783613 pickup Oct 9: 1 storage day, total \$460.35, one cent over, so M7 and nothing charged; 865-42661065 pickup Oct 10: 3 storage days, total \$460.34, exactly equal, so it goes through and credit falls to \$0.00. The over-limit case must run before the exact case because QA2 does not reset during the day.
   - The work **agrees**
7. Extension: 045-46809685 paid through Oct 9 (storage day 4), moved to Oct 13, owes \$1,016.40 (1 day x \$184.80 plus 3 days x \$277.20), no import service charge. 369-44030022 moved from Oct 9 to Oct 13 stays in free time: \$0.00, 'Update release' button, new release number.
   - The work **agrees**
8. Blocked lookups: 202-61333333 (available Sep 30 7:20 PM) shows M5 because R6 uses the actual time stamp, 001-24301690 (36 of 48 pieces) shows M4, 729-32592442 (no available time) shows M3. Held shipments such as 369-48223965 still quote (369-48223965 pickup Oct 9: 3 storage days, total \$373.55) but cannot be paid, M6. All of R1 to R22 can be covered with the loaded data within 60 cases, with no AWB paid twice by accident.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
