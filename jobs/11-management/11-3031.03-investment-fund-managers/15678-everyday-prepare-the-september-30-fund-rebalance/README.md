# Prepare the September 30 fund rebalance

[All jobs](../../../README.md) › [Management](../../README.md) › [Investment Fund Managers](../README.md) › everyday assignment for O\*NET task 15678

> **O\*NET task:** Manage investment funds to maximize return on client investments.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out a hospital system investment pool's quarter-end rebalancing trades and daily cash plan, then draft the letter directing the custodian to carry them out. |
|:---|:---|
| Employer (invented) | Elliott Sound Health, Seattle, WA |
| To hand over | Excel rebalance workbook and Word letter of direction to the custodian |
| Time a person needs from scratch | **7 hours** (three estimates: 7, 7, 8) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 9 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#pif-rebalance** | Monday, September 21, 2026
>
> **Angela Ivanova** 8:06 AM  
> Doris, I need the September 30 quarter-end rebalance of the Pooled Investment Fund finished today. Two files:
>
> 1. The rebalance workbook (.xlsx)
> 2. The letter of direction to Harbor Meridian (.docx), LOD-2026-09, dated today and ready for Curtis and me to sign
>
> **Angela Ivanova** 8:09 AM  
> Follow TI-PR-014 as written. In the workbook I want to see:
> - every account's 9/18 value, with the private funds and real estate rolled forward
> - pro forma values through October 30, and the adjusted targets
> - the trades by account, with notice deadline, trade date, cash date and estimated cost
> - class weights before and after, against policy ranges
> - operating cash for every business day from 9/21 to 10/30
>
> Live formulas, please. I will be clicking through them.
>
> **Angela Ivanova** 8:11 AM  
> The low point in operating cash is the number I'll check first. We have \$38 million going to Everett on October 1, and I don't want to be short. I also don't want money sitting in the STIF that could be in Treasuries.
>
> **Monique Fuller** 8:15 AM  
> Everything is in the folder: Harbor Meridian's 9/18 valuation, private fund activity, the cash calendar, dealing terms, the procedure and the June letter. Elijah's email from this morning has the custodian cutoffs. Obsidian has the longest notice period of the accounts we're likely to trade, so the letter can't slip past tomorrow morning.
>
> **Angela Ivanova** 8:17 AM  
> Use the June layout for the letter. Amounts and dates have to match the workbook exactly. Curtis reads every line, and so do I. No cover memo. If there's something we need to know before signing, put it in a short note at the top of the trade sheet.
>
> **Curtis Walker** 8:22 AM  
> I'm free to sign from 4:00 today.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [HMT\_7740\_Valuation\_2026-09-18.xlsx](inputs/HMT_7740_Valuation_2026-09-18.xlsx) · Excel workbook, 14 KB
- [LOD-2026-06\_June\_rebalance\_signed.docx](inputs/LOD-2026-06_June_rebalance_signed.docx) · Word document, 37 KB
- [Manager\_Dealing\_Terms\_2026.xlsx](inputs/Manager_Dealing_Terms_2026.xlsx) · Excel workbook, 7 KB
- [PIF\_Cash\_Calendar\_Sep21-Oct30\_2026.xlsx](inputs/PIF_Cash_Calendar_Sep21-Oct30_2026.xlsx) · Excel workbook, 11 KB
- [Private\_Fund\_Activity\_2026-09-18.xlsx](inputs/Private_Fund_Activity_2026-09-18.xlsx) · Excel workbook, 11 KB
- [Reynolds\_HMT\_cutoffs\_2026-09-21.eml](inputs/Reynolds_HMT_cutoffs_2026-09-21.eml) · email, 2 KB
- [TI-PR-014\_Rebalancing\_and\_Liquidity\_Procedure.pdf](inputs/TI-PR-014_Rebalancing_and_Liquidity_Procedure.pdf) · PDF, 7 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [LOD-2026-09\_September\_rebalance.docx](output/LOD-2026-09_September_rebalance.docx) · Word document, 38 KB
- [PIF\_Rebalance\_Workbook\_2026-09-30.xlsx](output/PIF_Rebalance_Workbook_2026-09-30.xlsx) · Excel workbook, 59 KB

LOD-2026-09\_September\_rebalance.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="LOD-2026-09_September_rebalance.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Angela, the rebalance workbook and LOD-2026-09 are finished. The letter is dated today and ready for you and Curtis to sign. Its amounts and dates match the trade sheet.
>
> **Operating cash:** the low point is **\$15,047,457 on October 28**, against the \$15.0 million floor. October 1 closes at \$26,895,013 after the \$38 million goes to Everett. Getting there means holding back \$8.4 million of the \$20 million bill maturing September 24; the other \$11.6 million is reinvested in Treasuries.
>
> | Letter no. | Account | Direction | Amount | Cash date |
> |---|---|---|---|---|
> | 1 | Kestrel Point S&P 500 | Withdraw | \$39.1M | 10/01 |
> | 2 | Halvorsen Large Cap Growth | Withdraw | \$52.5M | 10/01 |
> | 3 | Kestrel Point World ex-US | Contribute | \$15.6M | 10/01 |
> | 4 | Obsidian Emerging Markets | Contribute | \$18.7M | 9/30 |
> | 5 | Kestrel Point US Aggregate | Contribute | \$49.6M | 10/01 |
> | 6 | Reserve account, 9/24 bill | Transfer to operating cash | \$8.4M | 9/24 |
>
> Estimated cost is \$86,550. No class is outside its policy range before or after the rebalance.
>
> **Before you sign** (the first four are also at the top of the trade sheet):
> - **The cash margin is thin.** The low point is only \$47,457 above the floor. It counts \$6.84 million of October calls that are still estimates, plus a call payable in euros. If those come in higher, HMT would need a second direction by about October 20.
> - **Payment order matters on October 1.** Opening cash plus Puget's \$12.5 million covers Everett and the Foundation by about \$0.5 million. The \$65.2 million of index contributions should wait until the \$91.6 million of withdrawals arrives. The letter doesn't say this, so Elijah should arrange it with HMT.
> - **Halvorsen gives up 31% of its account.** Left alone, it would be 29.0% of US Equity against a 25% limit, so the procedure takes it back to 20%.
> - **The STIF ends at \$34.0 million on October 30.** Caldera's \$19.0 million arrives that day, so you'll need to decide then how much goes to Treasuries.
> - **One line differs from June.** The letter asks HMT to send notices "no later than September 22, 2026" instead of "today," because Curtis can't sign until 4:00.
>
> The signed letter must reach HMT by 10:00 a.m. PT tomorrow, which is also Obsidian's notice deadline. I left the signature and signing-date lines blank.
>
> Files are in output/:
> - PIF_Rebalance_Workbook_2026-09-30.xlsx
> - LOD-2026-09_September_rebalance.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | 5 minutes | 1 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The trades, dates and cash low point are right, and the letter matches the workbook. The 10:00 a.m. cutoff appears on the Policy tab, and the team already knows the letter must go tomorrow morning. It can be signed today.
- **Nothing** (the middle answer). The trades, dates and cash projection follow the procedure, and the letter matches the workbook. The 10 a.m. cutoff is missing from the trade sheet, but signing is today and the team already knows the letter goes by tomorrow morning.
- **Nothing**. The trades, dates and cash low point follow the procedure, and the letter matches the workbook. The 10:00 a.m. cutoff is on the Policy tab, and signing is planned for today. The Halvorsen note is right for today's figures.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **4 minutes**. Add a line to the trade sheet's "Before signing" note that the signed letter must reach Harbor Meridian by 10:00 a.m. PT on September 22, and reword the noon footnote to match.
- **5 minutes** (counts). Add a line to the trade sheet's top note saying the signed letter must reach the custodian by 10:00 a.m. PT September 22, and reword the noon footnote to match.
- **5 minutes**. Add a line to the "Before signing" note saying the signed letter must reach Harbor Meridian by 10:00 a.m. PT on September 22, and reword the noon footnote to match.

**Confirmed mistakes**

Mistakes that matter:

1. The trade sheet never tells the signers that the signed letter must reach the custodian by 10:00 a.m. PT on September 22. The only time it gives is noon, for the Treasury bill, so someone working to noon could miss the real cutoff. *(missing)*

Slips that would do no harm:

1. The Halvorsen note at the top of the trade sheet has fixed wording around live numbers. If inputs change so no Halvorsen trade is needed, it still says a \$0.0 million withdrawal is required. It is correct with today's figures. *(does not work)*

The verdict: The trades, cash projection, dates and costs are right, and the letter matches the workbook exactly. The one gap that matters is that the trade sheet gives signers a noon deadline but not the earlier 10:00 a.m. cutoff for the letter.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | about the same | about the same | about the same |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | better | better |
| What it does best | Every trade, roll-forward and daily cash balance follows the procedure, ties to the source files, and matches the letter to the dollar. | Every trade, date and cash figure follows the procedure, recalculates live, and matches between the workbook and a letter that is ready to sign. | Every trade, class weight and daily cash balance I recomputed from the source files matched, and the letter agrees with the workbook to the dollar. |
| What holds it back | The signing note omits the 10:00 a.m. September 22 deadline for the letter to reach the custodian, showing only noon for the bill. | The trade sheet gives only the noon bill deadline and leaves out the 10:00 a.m. September 22 cutoff for the signed letter. | The trade sheet omits the custodian's 10:00 a.m. September 22 letter cutoff and mentions only the noon bill deadline. |
| Why this grade | The trades and cash low point recompute correctly, including traps many would miss, and the letter is ready to sign. The missing 10 a.m. cutoff matters, but signing is planned for that afternoon and the team knows the urgency. | The hard parts are right: rolled-forward values, the forced Halvorsen withdrawal, and cash just above the \$15 million floor. The letter matches exactly. The missing 10:00 a.m. cutoff matters, but signing is today and the team knows the urgency. | The hard parts are right: trade sizes, the forced Halvorsen withdrawal, and the \$15.05 million cash low point. The letter is ready to sign. The missing 10:00 a.m. cutoff matters, but signing is today and staff already have it by email. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The trades, dates, costs and daily cash follow the written procedure and agree with the source files. The letter matches the workbook exactly, formulas are live, and the real risks are flagged. It can be signed today.
- **Nothing** (counts). The trades, dates and cash projection follow the written procedure and agree with the source files. The letter matches the workbook exactly, formulas are live, and the thin cash margin and payment timing are clearly flagged before signing.
- **Nothing**. I recalculated the trades, adjusted targets and daily cash from the source files, and all matched. The letter agrees with the workbook, follows the June layout and is ready to sign, with the real risks flagged.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The workbook follows the fund's procedure correctly, recalculates cleanly and keeps daily cash above the \$15 million floor. The letter's amounts and dates match it exactly and it is ready to sign. Checking against the source files turned up no mistakes.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | better | about the same |
| What it does best | Every trade, date and cash balance follows the procedure exactly, ties between letter and workbook, and traces through live formulas. | Trade amounts, dates and the \$15.05 million cash low point follow the procedure exactly, and the letter matches the live workbook line for line. | Every trade, date and cash balance follows the procedure and recalculates correctly, and the letter matches the workbook to the dollar. |
| What holds it back | The note above the trade sheet is dense, with six long lines, and the October 1 payment-order risk is left out of the letter. | The October 1 payment order is flagged only in the note and message, not in the letter, leaving Elijah to arrange it with the custodian. | The October 1 payment-order risk is flagged to the signers but left out of the letter, so someone must arrange it separately. |
| Why this grade | I recalculated the trades and they match. The cash low point is right, the letter can be signed as it stands, and it warns of real risks, such as payment order on October 1, that many professionals would miss. | It avoids every trap in the files: stale fund values, unconfirmed distributions, the holdback, the holiday and an oversized manager. The letter is ready to sign, the formulas are live, and the note raises the real risks. | I recomputed the values, targets and trades and they all agreed. It avoids the traps in the files, sizes cash just above the floor, and gives a letter ready to sign with useful warnings. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt 9/18 values from the HMT report and private fund activity, using each fund's own NAV date and EUR at 1.1738: total \$2,147,976,493.01, matches
- Rebuilt pro forma values through 10/30, with verbal distributions excluded and Caldera at 95%: total \$2,117,150,993.01, every class matches
- Recomputed adjusted targets and class trades: US Equity -91.6M, Non-US +15.6M, EM +18.7M, Core Fixed Income +49.6M, Liquidity Reserve +7.7M, all match
- Applied section 6 structure ranges: Halvorsen would be 29.0% so goes back to 20% (-52.5M), S&P index takes -39.1M, other active accounts stay in range, all match
- Ran operating cash independently for every business day, skipping 10/12: low of \$15,047,456.93 on 10/28, 10/1 close of \$26,895,012.93, 10/30 close of \$34,047,456.93, all match
- Checked the \$8.4M bill holdback: it is the smallest \$100,000 step that keeps cash at or above the \$15.0M floor
- Checked notice deadlines, trade dates, cash dates, bps and costs against the dealing terms: all correct, total \$86,550
- Compared the letter with the trade sheet and the June layout: amounts, dates, manager refs, section C totals and signers agree
- Recalculated the workbook in LibreOffice: no errors, stored values match, all checks OK
- Changed a capital call and a manager value as tests: trades, cash, labels and letter numbering updated correctly
- Compared account names, accruals and pending trades with the HMT report: no differences
- Checked the claims in the message and the pre-signing note (\$6.84M estimated calls, \$0.5M October 1 cover, 31% of Halvorsen, policy ranges): all true
- Looked at the rendered letter and at the main workbook sheets (trade sheet, cash, accounts, targets, sizing, flows, activity): readable, nothing cut off, cash chart matches the table

Inspector 2:

- Rebuilt 9/18 values independently in code: total \$2,147,976,493.01, with each account and class matching the Accounts tab, including the 3/31 NAV dates for Delmarch and Fairhaven and the EUR conversion
- Rebuilt pro forma values (total \$2,117,150,993.01): unnoticed distributions left out, Caldera at 95%, holdback kept in its class. All match
- Recomputed adjusted targets and class trades: US Equity -91.6M, Non-US +15.6M, EM +18.7M, Core FI +49.6M, Liquidity Reserve +7.7M. All match
- Tested the section 6 structure rule: Halvorsen would be 29.0% of US Equity, so it is cut by \$52.5M to 20%. Larch, Brannock and Tamarind stay in range with no trade. Correct
- Rebuilt daily operating cash 9/21-10/30: low \$15,047,456.93 on 10/28, 10/1 close \$26,895,012.93, 10/30 close \$34,047,456.93, and \$8.4M is the smallest \$100,000 step that reaches the floor. All match
- Checked notice deadlines, trade dates, cash dates and basis-point costs against the dealing terms and the 10/12 holiday: all correct, total cost \$86,550
- Compared policy targets, ranges, triggers, structure limits, dealing terms, flows, activity and Treasury holdings with the inputs: no transcription errors found
- Compared the letter line by line with the trade sheet, the June letter and Reynolds' email: amounts, dates, account numbers, manager references, section C totals, signers and layout all agree
- Recalculated the workbook in LibreOffice and changed inputs (larger call, flow moved to the holiday, smaller US Equity, distribution noticed): trades, notes and checks updated properly with no formula errors
- Checked the statements in message.md (31% of Halvorsen, \$0.5M cover on 10/1, \$6.84M of estimated calls, 10/20 timing for a second direction, one wording change from June): all supported
- Viewed the letter and the Trade Sheet, Weights, Cash and Accounts pages as images: legible, with no overlaps or cut-off figures

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Fund value at 9/18/2026 after rolling private and real estate NAVs forward is \$2,147,976,493.01, against \$2,145,122,305.01 on the custodian report. Only calls and distributions after each fund's own NAV date count (3/31 for four funds, 6/30 for the rest), with EUR at 1.1738. Rolled class values: Private Equity \$180,396,525.83, Private Credit \$77,446,582.00, Core Real Estate \$131,973,250.00.
   - The work **agrees**
2. Pro forma fund value through 10/30/2026 is \$2,117,150,993.01. The two verbal distributions (\$4.0M and \$1.5M) are excluded, only \$19.0M of the \$20.0M Caldera Bay redemption is counted, and the unit transfer has no effect.
   - The work **agrees**
3. Adjusted targets: US Equity 27.51%, Non-US Developed 14.00%, Emerging Markets 6.00%, Core Fixed Income 21.45%, Liquidity Reserve 5.00%. Private Equity (8.98%), Private Credit (4.01%), Core Real Estate (6.03%) and Diversifying (7.01%) are held at pro forma weight and their differences carried to US Equity and Core Fixed Income.
   - The work **agrees**
4. Class trades to the nearest \$100,000: US Equity -\$91.6M, Non-US Developed +\$15.6M, Emerging Markets +\$18.7M, Core Fixed Income +\$49.6M, leaving +\$7.7M net for the Liquidity Reserve. No class is outside its policy range before or after.
   - The work **agrees**
5. Account trades: withdraw \$39.1M from Kestrel Point S&P 500 and \$52.5M from Halvorsen; add \$15.6M to Kestrel Point World ex-US, \$18.7M to Obsidian Reach and \$49.6M to Kestrel Point US Aggregate. Halvorsen would be 29.0% of US Equity after the class trade, above its 25% limit, so it goes back to 20%. No other active account leaves its range.
   - The work **agrees**
6. Operating cash would fall to \$6,647,456.93 on 10/28 and 10/29 without a transfer, so \$8.4M of the \$20.0M bill maturing 9/24 is moved to operating cash and the other \$11.6M is reinvested. The low point becomes \$15,047,456.93. Balances are then \$30,145,012.93 on 9/30, \$26,895,012.93 on 10/1 and \$34,047,456.93 on 10/30.
   - The work **agrees**
7. All manager trades have trade date 9/30/2026. Notice deadlines: Obsidian 9/22, Halvorsen 9/23, World ex-US 9/28, S&P 500 and US Aggregate 9/29. Obsidian cash is due 9/30; all other trade cash settles 10/1. The signed letter must reach the custodian by 10:00 a.m. PT on 9/22.
   - The work **agrees**
8. Estimated trading cost is \$86,550: S&P 500 \$3,910, Halvorsen \$21,000, World ex-US \$9,360, Obsidian \$37,400, US Aggregate \$14,880. The bill maturity transfer costs nothing. Net effect of the letter on operating cash is +\$16.1M: +\$8.4M on 9/24, -\$18.7M on 9/30 and +\$26.4M on 10/1.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
