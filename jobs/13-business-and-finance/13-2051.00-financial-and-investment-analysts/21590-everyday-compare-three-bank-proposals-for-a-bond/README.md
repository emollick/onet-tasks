# Compare three bank proposals for a bond refunding

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Financial and Investment Analysts](../README.md) › everyday assignment for O\*NET task 21590

> **O\*NET task:** Employ financial models to develop solutions to financial problems or to assess the financial or capital impact of transactions.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build an Excel model comparing three banks' offers to refinance a county water authority's 2016 bonds, showing savings, costs and a recommendation. |
|:---|:---|
| Employer (invented) | Ormewood Public Finance, LLC (municipal advisory firm), Atlanta, GA |
| To hand over | Excel workbook with one-page summary |
| Time a person needs from scratch | **11 hours** (three estimates: 11, 11, 14) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 10 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Hollis County refunding: bank comparison**
>
> I'm out from Friday the 23rd, so this one is yours. Hollis County Water and Sewerage Authority wants to refund its Series 2016 bonds with a bank-placed bond closing March 26. Three banks have proposed. I have collected everything but have not started the model.
>
> **What's needed:** one Excel workbook (.xlsx) comparing the three proposals, to Teresa Ferguson by end of day Monday, January 26. She takes it to the Authority's finance committee on Thursday the 29th, and it goes in their packet.
>
> **First tab:** a summary that prints on one page, for the committee. For each bank, show the par amount, annual savings, total savings, net PV savings in dollars and as a percent of refunded par, all-in TIC, prepayment terms, and whether it meets the debt policy. End it with which proposal we recommend and why, in a few sentences.
>
> **Behind it, for each bank:**
> - sources and uses
> - debt service schedule by payment date
> - savings by fiscal year against the Series 2016 bonds, with the PV
>
> Run First Oconee at all three reset rates on the deal sheet. Also give the reset rate at which its net PV savings fall to 3.0%, and the one at which they drop to the level of the better of the two fixed-rate proposals.
>
> Keep the formulas live. Teresa will change rates and costs if a bank moves.
>
> **In the folder:**
> - Official statement excerpt for the 2016 bonds
> - The three proposals. They don't all count days or charge fees the same way.
> - Gloria Moreno's email on how the Authority wants this structured
> - Cumberland's year-end account statement
> - The Authority's debt policy excerpt
> - Our deal sheet: costs, calendar and the basis for the numbers
>
> Samir West  
> Ormewood Public Finance, LLC  
> January 21, 2026

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Cumberland\_Trust\_statement\_Q4\_2025.pdf](inputs/Cumberland_Trust_statement_Q4_2025.pdf) · PDF, 3 KB
- [Hollis\_2026\_deal\_sheet.xlsx](inputs/Hollis_2026_deal_sheet.xlsx) · Excel workbook, 11 KB
- [Hollis\_Series2016\_OS\_excerpt.pdf](inputs/Hollis_Series2016_OS_excerpt.pdf) · PDF, 9 KB
- [Hollis\_WSA\_debt\_policy\_excerpt.docx](inputs/Hollis_WSA_debt_policy_excerpt.docx) · Word document, 37 KB
- [Moreno\_email\_2026-01-20.eml](inputs/Moreno_email_2026-01-20.eml) · email, 3 KB
- [Proposal\_First\_Oconee\_Bank.pdf](inputs/Proposal_First_Oconee_Bank.pdf) · PDF, 4 KB
- [Proposal\_Merritt\_Public\_Capital.pdf](inputs/Proposal_Merritt_Public_Capital.pdf) · PDF, 4 KB
- [Proposal\_Southlake\_Bank.pdf](inputs/Proposal_Southlake_Bank.pdf) · PDF, 4 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Hollis\_2026\_Refunding\_Bank\_Comparison.xlsx](output/Hollis_2026_Refunding_Bank_Comparison.xlsx) · Excel workbook, 98 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Teresa (cc Samir),
>
> The bank comparison workbook is ready. The first tab is the committee's one-page summary. Each bank's sources and uses, debt service schedule, and savings by fiscal year are behind it. The whole workbook prints on 23 pages.
>
> **We recommend Merritt.** It has the higher savings of the two proposals that meet the debt policy. Its rate is fixed to 2038, and it can be prepaid at par three years earlier than Southlake.
>
> | | Merritt | Southlake | First Oconee at 3.18% | at 4.74% | at 6.50% |
> |---|---|---|---|---|---|
> | Par | \$8,504,000 | \$8,535,000 | \$8,507,000 | \$8,507,000 | \$8,507,000 |
> | Annual savings to FY2033 (average) | \$138,198 | \$135,780 | \$158,417 | \$158,417 | \$158,417 |
> | Annual savings after FY2033 (average) | \$138,163 | \$135,558 | \$158,414 | \$121,011 | \$78,814 |
> | Total savings | \$1,658,201 | \$1,628,248 | \$1,900,987 | \$1,713,974 | \$1,502,986 |
> | Net PV savings | \$319,538 | \$295,557 | \$516,445 | \$380,436 | \$226,989 |
> | % of refunded par | 3.43% | 3.17% | 5.54% | 4.08% | 2.44% |
> | All-in TIC | 3.81% | 3.86% | 3.40% | 3.68% | 3.99% |
> | Meets debt policy | Yes | Yes | No (tested at 6.50%) | | |
>
> **Questions to expect on Thursday**
> - **How much is the Authority's own money?** For Merritt, \$1,020,525 of the \$1,658,201 is the reserve coming back. That leaves \$637,676 of new savings, about \$53,100 a year.
> - **Does that count what the reserve earns now?** No. It earned \$9,838 last quarter, and the dollar savings do not subtract that. Net PV savings deduct the reserve at face, as the deal sheet says.
> - **Why not First Oconee?** It saves about \$20,000 a year more than Merritt through FY2033, and it comes out ahead unless the reset is above 5.44%. But the policy tests it at its 6.50% maximum, where it falls short. It could go to the Board only as an exception.
>
> **First Oconee break-even reset rates**
> - **Net PV savings fall to 3.0%:** at a 5.90% reset, which a 5-year Treasury of 5.22% would produce.
> - **Net PV savings fall to Merritt's level:** at a 5.44% reset, or a Treasury of 4.63%.
>
> **If a bank moves**
> - **Southlake** would need a rate of about 3.47% to match Merritt. Dropping its 0.30% fee would also put it slightly ahead.
> - **First Oconee** would pass the 3.0% test with a maximum rate of 5.89% or lower. At 5.43% or lower it would match or beat Merritt even in the worst case.
>
> **Changing inputs**
> - Change only the blue cells on the Inputs tab.
> - If a change undercuts the recommendation, its heading on the summary turns into a review warning. The figures in the recommendation update, but the reasoning does not, so reread it after any change.
>
> **My judgment calls**
> - Annual savings are within \$1,000 of each other for both fixed-rate banks, and for First Oconee at its initial rate. That is about as level as \$1,000 principal amounts allow.
> - Bond counsel should confirm that each bank's covenants are no more restrictive than the existing resolution (policy 5.3). Our excerpts show only the 1.20x rate covenant.
> - Merritt's and First Oconee's rate holds end April 3, eight days after closing. Acceptance is due in writing by February 13.
>
> The file is `output/Hollis_2026_Refunding_Bank_Comparison.xlsx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | 5 minutes | 1 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. I recalculated savings for all three banks and they match. Everything requested is there, and the one-page summary supports its recommendation. The two wording faults change neither today's figures nor the choice of Merritt.
- **Nothing** (the middle answer). I recalculated every bank's savings and they match. The one-page summary answers the request and the advice follows the debt policy. The two confirmed faults are a loose phrase and a sentence that is true at today's rates; neither changes the decision.
- **Nothing**. The savings figures I recalculated matched, everything requested is there, and the recommendation follows the debt policy. One loosely worded phrase and one fixed sentence, wrong only if Merritt's rate drops below Southlake's, would not change the committee's decision.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **5 minutes**. In the Summary tab's recommendation, reword the First Oconee sentence to say it saves more in today's dollars (net PV savings) below 5.44%, then check the page still prints properly.
- **5 minutes** (counts). In the Summary recommendation, change "more overall" to say First Oconee saves more in today's dollars below 5.44%, keeping the live rate link, and check the page still prints properly.
- **5 minutes**. In the Summary tab's recommendation, change "more overall" to say First Oconee saves more in today's dollars (net PV savings) below 5.44%, then check the page still prints properly.

**Confirmed mistakes**

Mistakes that matter:

1. The recommendation says First Oconee saves "more overall" than Merritt if its reset rate is below 5.44%. That holds only for savings in today's dollars, which it does not say. In total dollars, First Oconee is ahead only below about 5.21%. *(reasoning or advice)*

Slips that would do no harm:

1. The sentence "Southlake's rate is lower" is fixed text. If Merritt cuts its rate to 3.50%, the committee page still says it, wrongly, and the workbook's checks still read "ALL OK". The check should compare the two rates. *(does not work)*

The verdict: The workbook compares the three banks correctly, stays live when rates change, and soundly recommends Merritt. One summary sentence overstates when First Oconee would save more, because it does not say the 5.44% rate applies only to savings in today's dollars.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | better |
| Finish | better | better | better |
| What it does best | The numbers follow the deal sheet exactly, handle each bank's day count and fees correctly, and stay live when a rate or cost changes. | A fully live model that sizes, levels and compares all three banks correctly, showing savings before and after the Authority's own reserve money. | Every bank's figures follow the deal sheet and recalculate correctly when rates or costs change, with the policy test applied at First Oconee's maximum rate. |
| What holds it back | The recommendation says First Oconee saves "more overall" below 5.44% without saying that is in today's dollars; in total dollars the figure is about 5.21%. | The recommendation says First Oconee saves "more overall" below 5.44% without saying this holds only in present-value terms. | The recommendation says First Oconee saves "more overall" below 5.44% without saying that is in today's dollars; in total dollars the line is about 5.21%. |
| Why this grade | It delivers everything asked, with correct figures, a one-page committee summary, the reserve shown before and after, and a sound recommendation. One loosely worded sentence needs a quick fix but changes no decision. | Every requested figure is there and follows the agreed basis, the policy test is applied properly, and changed rates flow through with a warning. One loosely worded sentence needs fixing, but the advice stands. | The numbers, break-even rates and recommendation are right, the committee page fits one sheet and shows savings before and after the reserve, and formulas stay live. One loosely worded sentence needs a quick fix. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. My recalculation matched the savings figures, and the workbook updates when inputs change. One sentence omits that its 5.44% crossover is in today's dollars, but the line above it says so, and the recommendation is unaffected.
- **Nothing** (counts). An independent recalculation matched every headline figure, the workbook updates when rates change, and the summary fits one page. One loosely worded sentence about First Oconee's overall savings does not affect the recommendation or any decision.
- **Nothing**. I recomputed the savings figures and they match; formulas update when rates change. One sentence omits "present value", but the line just above it says so, and the recommendation does not depend on it.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The summary says First Oconee saves "more overall" than Merritt if its reset rate is below 5.44%, without saying this means present value. In total dollars, the crossover is about 5.20%, so the sentence is wrong for resets between the two. *(wording)*

The verdict: The workbook compares the three banks correctly, stays live when rates or costs change, and soundly recommends Merritt on a clear one-page summary. One sentence about when First Oconee saves more should say it means present value; the recommendation is unaffected.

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
| What it does best | A fully live model handles each bank's different fees and day counts correctly, re-levels savings when rates change, and flags when the recommendation no longer holds. | It handles each bank's different day count, fees and reset terms correctly in live formulas, and tests First Oconee at its maximum rate as policy requires. | A fully live, correct model handles each bank's day count, fees and reset, and shows savings before and after the Authority's own reserve. |
| What holds it back | The one-page summary is dense for new committee members, and "more overall" below 5.44% does not say it means present value. | The one-page summary is dense, and it says First Oconee saves "more overall" below a 5.44% reset without saying that means present value. | The one-page summary is dense, and it says First Oconee saves "more overall" below 5.44% without saying that means present value. |
| Why this grade | Every requested figure is there and follows the agreed basis. The formulas respond properly to changed rates, the reserve money is shown before and after, and the recommendation follows policy. Only one loosely worded sentence was found. | The numbers are right, everything requested is there, and the committee page shows savings before and after the Authority's own reserve money. The recommendation follows the debt policy. The only slip is one loosely worded sentence. | Everything requested is there and the numbers hold. Inputs can be changed and the results update, with a warning if the recommendation stops following. It answers the committee's likely questions. The only slip is one loosely worded sentence. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all three proposals in my own code (sizing, accrued interest, level savings, debt service, PV at 3.60%, TIC). Par, total savings, net PV savings, % of refunded par and TIC matched for all five cases, to the cent or rounding.
- Escrow: 86 days on 30/360 at \$427,725 a year gives \$102,178.75 accrued interest and a \$9,417,178.75 deposit. It matches.
- Series 2016 principal, coupons and interest by year agree with the Official Statement and the Cumberland balance of \$9,315,000.
- Southlake's Actual/360 day counts (128, 184, 181, 182) and its 0.30% fee, sized on par, are handled correctly.
- First Oconee break-evens: my model gives 5.898% for 3.0% and 5.438% for Merritt's level, with Treasuries of 5.22% and 4.63%. They match.
- Claims in the message hold: Southlake at 3.47% or with no fee edges past Merritt, First Oconee passes with a 5.89% cap and matches Merritt at 5.43%, and the reserve earned \$9,838 last quarter.
- Changed rates, fees, costs, dates, caps and day count in about 20 recalculations. Everything updated with no formula errors, and the review warning fired when the ranking or a policy result changed.
- Bank terms, prepayment, rate holds, acceptance date and debt policy sections 5 and 6 were checked against the inputs. They match.
- Printed to PDF: 23 pages as stated, with the summary on one page and readable.

Inspector 2:

- Built an independent model from inputs/ (escrow \$9,417,178.75, costs, sizing, level principal, 30/360 and Actual/360 interest). Par, rounding amount, total savings, net PV savings, percent and all-in TIC matched for Merritt, Southlake and First Oconee at all three reset rates.
- Solved the First Oconee break-evens by bisection on the full schedule: 5.898% (5-year Treasury 5.22%) and 5.438% (Treasury 4.63%). Both match the workbook.
- Checked Series 2016 principal, coupons and interest by year against the Official Statement, and refunded par of \$9,315,000 against the Cumberland statement. All agree.
- Checked bank rates, fees, counsel costs, day counts, prepayment terms, rate holds and caps against the three term sheets. All agree.
- Checked the policy tests (3.0% minimum, no extension, no yearly increase, maximum-rate test) against sections 5 and 6. They are applied correctly.
- Checked savings levelness with an independent search for the narrowest possible gap. The submitted schedules are at or very near the best that \$1,000 principal amounts allow.
- Changed inputs in 18 recalculated scenarios (rates, fee, costs, day count, reset cap, closing date). Par, schedules, TIC and break-evens updated, and the recommendation warning appeared when the ranking or a policy result changed.
- Tested the message's 'if a bank moves' claims: Southlake at 3.47%, Southlake with no fee, and First Oconee maximum at 5.89% and 5.43%. All are true.
- Checked the message table and the reserve figures (\$1,020,525, \$637,676, about \$53,100 a year, \$9,838 last quarter). All are correct.
- Rendered the workbook: 23 pages as stated, the summary fits one page, and no cut-off or unreadable cells were found.
- Checked that every requested item is present: summary fields, recommendation, and sources and uses, payment-date schedule and fiscal-year savings with PV for each bank.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Refunded bonds and escrow: \$9,315,000 par (2027-2038 maturities, excluding the Feb 1, 2026 payment) plus \$102,178.75 accrued interest (86 days 30/360 on \$427,725 annual interest) = \$9,417,178.75. Series 2016 debt service being replaced totals \$12,217,862.50.
   - The work **agrees**
2. New par, after the \$1,020,525 reserve contribution and \$100,035 common costs: Merritt \$8,504,000; Southlake \$8,535,000 (includes \$25,605 origination fee and \$12,000 counsel); First Oconee \$8,507,000. Rounding excess about \$811, \$706 and \$811.
   - The work **agrees**
3. Merritt (3.59% fixed, 30/360): level savings about \$138,200 a year, gross savings about \$1,658,200, about \$638,500 after the reserve; net PV savings at 3.60% about \$319,500 = 3.43% of refunded par; all-in TIC about 3.81%. Meets policy.
   - The work **agrees**
4. Southlake (3.52% fixed, Actual/360, 0.30% fee): level savings about \$135,700 a year, gross about \$1,628,600, about \$608,800 after the reserve; net PV savings about \$295,600 = 3.17%; all-in TIC about 3.86%. Meets policy, but worse than Merritt despite the lower quoted rate.
   - The work **agrees**
5. First Oconee, principal fixed at the 3.18% schedule, savings about \$158,400 a year through FY2033. Net PV savings: 3.18% reset about \$516,400 = 5.54% (TIC 3.40%); 4.74% reset about \$380,400 = 4.08% (TIC 3.68%); 6.50% cap about \$227,000 = 2.44% (TIC 3.99%), with lowest annual savings about \$28,750 in FY2034.
   - The work **agrees**
6. First Oconee break-even reset rates: net PV savings fall to 3.0% of refunded par (about \$279,450) at about 5.90%, and equal Merritt's at about 5.44%.
   - The work **agrees**
7. Policy result: section 6.4 tests First Oconee at its 6.50% maximum, where 2.44% is below the 3.0% minimum, so it can go forward only as a Board exception. No proposal increases debt service in any fiscal year or extends maturity.
   - The work **agrees**
8. Expected recommendation: Merritt. It is the better of the two proposals that meet policy on PV savings, annual savings and TIC, and has the earlier par prepayment date (Feb 1, 2031 against Feb 1, 2034). A sound summary notes that First Oconee saves more if the reset stays below about 5.44%. Small differences from principal rounding are acceptable (about \$1,000 in a year, a few hundred dollars of PV).
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
