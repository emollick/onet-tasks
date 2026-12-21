# Verify the June 30 derivative fair values

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Financial Quantitative Analysts](../README.md) › demanding assignment for O\*NET task 15996

> **O\*NET task:** Devise or apply independent models or tools to help verify results of analytical systems.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build an independent valuation of an oil producer's hedge book, test the risk system's results against it, and say whether the system's number can be booked. |
|:---|:---|
| Employer (invented) | Wray Mesa Resources, Inc. (oil and gas producer, about 200 employees), Denver, CO |
| To hand over | Excel verification workbook, two-page Word memo, and model code if used |
| Time a person needs from scratch | **34 hours** (three estimates: 32, 34, 38) |
| Left for a person after the AI | **14 minutes**, so 99.3% of a person's time is saved (three judges: 12 minutes, 14 minutes, 37 minutes) |
| Mistakes that matter | **2**, and 3 harmless slips |
| The AI worked for | 21 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Agnieszka Kaplan, Director, Market Risk <akaplan@wraymesaresources.com>  
> **To:** Kwame Woods <kwoods@wraymesaresources.com>  
> **Date:** Tuesday, July 7, 2026, 7:48 AM  
> **Subject:** Q2 derivative fair value: independent verification
>
> Kwame,
>
> You have the Q2 verification. Marisol ran StratumRM for June 30 last Wednesday. It shows a net liability of \$11,089,741 on 32 open deals. Omar books derivatives Friday and will not post anything until I sign off.
>
> Build your own valuation of every open deal from the signed confirmations and the June 30 market data, and test Stratum against it leg by leg. Follow TR-07. I want to know whether the Stratum number can be booked and, if it can't, what number should be.
>
> For every difference, give me the cause, what it is worth in dollars, and which quarters it affects. "Model difference" is not a cause. If something is too small to matter, say so and show the amount.
>
> Send me by end of day Thursday:
>
> 1. An Excel workbook (.xlsx) with your value beside Stratum's for all 507 legs, the differences explained by cause, and the fair value you support for each ISDA agreement, split current and non-current. The auditors will pick legs at random and recompute them, so show the forward, volatility, time, discount factor and unit value for each leg.
> 2. A memo to me (.docx), two pages at most. I will forward it to Omar Spencer and Katherine Murphy, and then to the auditors. Start with whether we book the number. Omar is an accountant, not a quant, so write it for him.
> 3. Your model code, if you use any.
>
> In the folder:
>
> - the Stratum report (FV-210, FV-215 and the deal list) and Stratum's methods note
> - signed confirmations for the 32 deals
> - market data for June 30 and March 31, and NYMEX settlements for the first half
> - counterparty statements and Legal's ISDA register
> - TR-07
> - Winona's Q1 workbook
>
> I can't get you anything beyond these before Friday. Where you have to make an assumption, state it and tell me how much the answer moves if it is wrong.
>
> Agnieszka

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Confirmations\_Open\_20260630.pdf](inputs/Confirmations_Open_20260630.pdf) · PDF, 82 KB
- [Counterparty\_Statements\_20260630.pdf](inputs/Counterparty_Statements_20260630.pdf) · PDF, 9 KB
- [FV\_Verification\_2026Q1.xlsx](inputs/FV_Verification_2026Q1.xlsx) · Excel workbook, 84 KB
- [ISDA\_Register.xlsx](inputs/ISDA_Register.xlsx) · Excel workbook, 6 KB
- [MktData\_20260331.xlsx](inputs/MktData_20260331.xlsx) · Excel workbook, 18 KB
- [MktData\_20260630.xlsx](inputs/MktData_20260630.xlsx) · Excel workbook, 18 KB
- [NYMEX\_Settlements\_2026H1.csv](inputs/NYMEX_Settlements_2026H1.csv) · CSV table, 25 KB
- [StratumRM\_FV210\_20260630.xlsx](inputs/StratumRM_FV210_20260630.xlsx) · Excel workbook, 47 KB
- [StratumRM\_Valuation\_Methods\_9.4.pdf](inputs/StratumRM_Valuation_Methods_9.4.pdf) · PDF, 5 KB
- [TR-07\_Derivative\_Valuation\_Policy.docx](inputs/TR-07_Derivative_Valuation_Policy.docx) · Word document, 38 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [model/build\_workbook.py](output/model/build_workbook.py) · Python code, 76 KB
- [model/fv\_model.py](output/model/fv_model.py) · Python code, 19 KB
- [Q2\_2026\_FV\_Memo.docx](output/Q2_2026_FV_Memo.docx) · Word document, 40 KB
- [Q2\_2026\_FV\_Verification.xlsx](output/Q2_2026_FV_Verification.xlsx) · Excel workbook, 679 KB

Q2\_2026\_FV\_Memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Q2_2026_FV_Memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Q2_2026_FV_Memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Agnieszka,
>
> Do not book the Stratum number. Book a net liability of **\$10,954,095** instead of \$11,089,741, by manual entry. The workbook, the memo (two pages, written for Omar) and the model code are ready.
>
> **Why not book it, when the totals are only \$135,646 apart?** Large errors in Stratum happen to cancel in the total, but not on the balance sheet. Non-current assets are understated by \$5.35 million and non-current liabilities by \$5.07 million. Both are over the \$2.0 million materiality amount. The 1% portfolio test passes at 0.15% only because it nets; eight deals fail the \$300,000 test.
>
> | Cause | June 30 effect (incl. credit) | Quarters |
> |---|---|---|
> | July gas priced on the August contract | +\$567,409 | Q1, Q2, probably earlier |
> | Average-price oil options, wrong since release 9.4: collars and puts | +\$1,658,111 | Q2 only |
> | Same error on the two extension rights | –\$7,810,345 | Q2 only |
> | Oil average taken from one contract all month | +\$1,715,941 | Q1, Q2, probably earlier |
> | Extension rights valued as twelve options, not one | +\$3,894,467 | Q1, Q2 |
> | Two Hollis & Rhine companies netted as one | +\$103,773 | Q1, Q2 |
> | Discounting to month-end, too small to matter | +\$6,292 | Every quarter |
>
> I reproduced Stratum's value on all 507 legs to within \$1 before changing anything, so no difference is left unexplained.
>
> **Before you forward the memo:**
>
> 1. **March 31 was also misstated.** We booked a net asset of \$21,021,037; I support \$25,301,724, which is \$4.28 million higher. Winona's check passed because it used Stratum's own inputs. Omar and Katherine need to decide with the auditors how to correct it. If nobody does, the \$4.28 million falls into second-quarter earnings.
> 2. **The largest judgement is the volatility on the two extension rights.** The other common method would cut the liability by \$1.39 million, but would not make Stratum's number bookable. Union Prairie's mark is within \$64,000 of mine. Ostrander's statement leaves its extension out, so that \$6.0 million (before credit) has no outside check. Please have Treasury ask Ostrander for it.
> 3. **I could not value December 31, 2025.** Two of the errors probably affected it, but the folder has no price curve for that date.
> 4. **Cordillera's statement is dated June 29, not June 30.** I compared it with my estimate of that day's prices.
>
> The auditors can type any Leg ID on the "Leg check" sheet to see that leg recomputed step by step. All eleven assumptions are on the "Assumptions" sheet with dollar effects. The "Reviewed by" line is blank for you.
>
> Files are in output/:
> - Q2_2026_FV_Verification.xlsx
> - Q2_2026_FV_Memo.docx
> - model/fv_model.py
> - model/build_workbook.py

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **12 minutes**. The valuation, balances to book and causes are sound and well evidenced. But the memo goes on to the accountant, finance chief and auditors, and it names the wrong gas contract for March and garbles its key earnings sentence.
  - Say that the March 31 gas error came from the April contract, not July, in the memo's cause table, the workbook's cause notes and the message. (10 minutes)
  - Fix the garbled memo sentence on second-quarter earnings so it reads 'Before tax, settlements and premiums'. (2 minutes)
- **14 minutes** (counts). The answer, the balances to book and the leg-by-leg support are sound and can be checked. Only short wording corrections are needed before the memo goes to the finance chief and auditors; no figure changes.
  - Correct the March 31 gas explanation in the memo and workbook: the error was on the April contract, settled at \$2.614 but priced at \$2.694, not July. (12 minutes)
  - Fix the garbled memo sentence on second-quarter earnings so it reads 'Before tax, settlements and premiums', since the finance chief and auditors will read it. (2 minutes)
- **37 minutes**. The valuation is sound, ties out on every leg and answers whether to book. But the memo goes to the accountant and auditors, and it names the wrong month for one March error and offers an entry that contradicts its advice.
  - Correct the gas error's description in the memo and workbook: the March 31 amount came from the April contract (\$2.614 against \$2.694 used), not July. (15 minutes)
  - Replace the journal entry, which assumes Stratum's balances are loaded first, with one from the March 31 ledger balances, and point the memo to it. (20 minutes)
  - Fix the garbled sentence on second-quarter earnings in the memo, which repeats 'and premiums', before it goes to the accountant and auditors. (2 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The memo, workbook and message blame the \$188,952 March 31 gas error on the July contract. It was the April contract, which settled March 27 at \$2.614 while Stratum used \$2.694. Auditors correcting March would look at the wrong month. *(fact or figure)*
2. The memo tells the accountant to post nothing from Stratum, but the only journal entry supplied works only if Stratum's balances are loaded first. He must build the entry for the recommended route himself. *(reasoning or advice)*

Slips that would do no harm:

1. The memo's key sentence on second-quarter earnings is garbled: 'Before tax, settlements and premiums and premiums'. It should read 'Before tax, settlements and premiums'. The dollar figures are right. *(wording)*
2. The memo's table of causes says it may be out by \$1 or \$2 from rounding, but the March 31 column is out by \$9. The workbook's \$10 rounding line was left out. *(fact or figure)*
3. A workbook note says the averaging error on the extension rights 'hides most of' the twelve-options error. At \$8.2 million against \$4.1 million, it more than reverses it, so Stratum understates that liability overall. *(wording)*

The verdict: The valuation is sound: it rightly rejects the system's number, supports a \$10.95 million net liability and explains every difference. But it blames a March 31 gas error on the wrong month, and its only journal entry does not fit its own booking instruction.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | It finds every hidden error behind a nearly matching total, prices each one, and backs the replacement figure with live, checkable leg calculations. | It reproduces Stratum on all 507 legs, then traces the difference to specific, priced causes and gives a supported balance for each agreement. | It reproduces Stratum on all 507 legs, then traces every dollar of difference to a named cause, exposing large errors that cancel in the total. |
| What holds it back | The March gas error is pinned on the wrong contract month, and the only journal entry supplied does not fit the recommended booking route. | The March 31 gas error is blamed on the July contract instead of April, and no ready entry is given for the recommended booking route. | It blames the wrong gas contract month for the March 31 error, and gives no ready journal entry for the manual booking it recommends. |
| Why this grade | The booking answer is clear, well supported and close to the banks' own valuations. It also uncovers a \$4.28 million first-quarter error. The wrong contract label, ill-fitting journal entry and garbled phrase are quick fixes that leave the June balances unchanged. | It finds large errors hidden by a nearly matching total, gives bookable balances, and shows March was misstated too. Most professionals would miss or misprice a cause. The wrong month label and missing entry are quick fixes. | It gives a clear, supported number to book, explains offsetting multimillion-dollar errors and finds March 31 was also wrong. The mislabelled gas month, missing entry and a garbled sentence are quickly fixed and leave the June 30 figures intact. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Read the request, TR-07, methods note, all 32 confirmations, the ISDA register, both market files and the counterparty statements: the terms, volumes, strikes and extension rights the model uses match the confirmations
- Ran fv\_model.py for June 30: 32 deals, 507 legs, Stratum re-created at -11,345,538 risk-free and -11,089,741 fair value; supported value -11,469,839 risk-free and -10,954,095 with credit. Matches the memo and workbook
- Ran fv\_model.py for March 31: 25 deals, 465 legs, booked 21,021,037 (re-created to within \$10), supported 25,301,724, difference 2.995% of gross. Matches the memo
- Rebuilt the workbook with build\_workbook.py, recalculated it in LibreOffice and compared every cell with the submitted file: no differences and no error cells
- Set 13 different Leg IDs on the Leg check sheet (July gas, gas options, average options, both extensions, basis, bullet swap): each recomputes to the Legs value with no meaningful difference
- Checked pricing dates and the contract roll for July 2026 (14 days CLQ6, 8 days CLU6, 74.08), the fifth-business-day payment dates around July 4, Labor Day and New Year, and the NGN6 final settlement of 2.948 on June 26: correct
- Recomputed the deal limit test (eight deals over \$300,000), the portfolio test (0.15%), and the balance sheet lines against FV-215 (5.35m and 5.07m): correct
- Checked credit by ISDA agreement, own versus counterparty spread, no Hollis & Rhine set-off, and the split of the extension value by discounted volume: consistent with TR-07 sections 4 and 5
- Checked the counterparty statement comparison, including the Cordillera June 29 date and Ostrander's excluded extension: signs, gaps and the \$77,000 and \$64,000 claims hold
- Added up both columns of the memo's cause table: June 30 is off by \$2, March 31 is off by \$9
- Viewed both memo pages and the first workbook pages: the memo is two pages and readable; one sentence has duplicated words

Inspector 2:

- Read the 32 confirmations and compared terms with the Trade terms sheet and DL-100: all agree.
- Re-ran fv\_model.py: 32 deals, 507 legs, risk-free -11,469,839, fair value -10,954,095, current/non-current split as reported.
- Stratum re-creation: every one of the 507 June legs and 465 March legs matches to within \$1; credit adjustment matches FV-215 (255,797) and the March booking (107,397).
- Checked WTI average forwards independently against the First Nearby roll and the holiday list: no mismatches. Spot-checked payment dates: correct.
- Simulated both extension options (2 million paths): -5.999m and -7.143m against -6.006m and -7.151m reported. Agrees.
- Rebuilt the workbook with build\_workbook.py and recalculated it: no cell differs from the submitted file and there are no formula errors.
- Typed 22 different Leg IDs, covering every index and position type plus July legs, into Leg check: each ties to the Legs sheet.
- TR-07 tests: 0.148% portfolio ratio, eight deals over \$300,000, and line differences of +5.35m and -5.07m all confirmed.
- Counterparty marks traced to the statements, including the sign flip and the Cordillera June 29 date: correct. Largest gap is \$76,673.
- March 31: 3.0% of gross value, two deals over \$300,000 and Winona's largest leg difference of \$26 all confirmed.
- Traced the March 31 amount for cause 1 to its legs: it comes entirely from April gas legs, not July.
- Viewed both memo pages and five of the 14 workbook page images: memo is two pages and legible, with one garbled sentence.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. METHOD. All values are in USD from the Company's side. A second model written from the delivered files alone gives the same totals to the dollar.<br>Oil calendar-month forward: average, over NYMEX settlement days in the month, of the contract with the earliest last trade date on or after that day. July 2026 is \$74.082 (Stratum \$74.50); December 2026 \$69.534 (Stratum \$69.76); December 2027 \$64.790 (Stratum \$64.87). Oil options: two-moment lognormal match on the actual daily fixings, each contract's volatility read at strike / futures price, full correlation; a 400,000-path simulation agrees to within about 0.03 per barrel. Gas options: Black-76 to the last trade date. July 2026 gas: fixed at \$2.948, intrinsic value only. Extension: one Black-76 option on the discounted-volume-weighted strip, expiring on the notice date. Discounting to the fifth NYMEX business day after month-end.
   - The work **agrees**
2. JUNE 30, 2026 TOTALS (Stratum / independent)<br>Risk-free: -11,345,538 / -11,460,736. Difference -115,198.<br>Credit adjustment: +255,797 / +515,432.<br>Fair value: -11,089,741 / -10,945,304.<br>Gross (sum of absolute Stratum legs) 83,732,030. Sum of absolute leg differences about 51.3M (depends on how extension value is spread over months).
   - The work **agrees**
3. RISK-FREE BY LEG TYPE (Stratum / independent)<br>Swaps incl. basis and bullet -3,827,265 / -2,298,632. Puts owned +26,452,618 / +50,401,987. Calls sold -22,410,552 / -38,931,920. Puts sold -2,366,844 / -7,484,183. Extension options -9,193,496 / -13,147,988 (WM-26-0009 -4,760,288 / -5,997,618; WM-26-0012 -4,433,208 / -7,150,370). Excluding extensions the independent total is +1,687,252.
   - The work **agrees**
4. BRIDGE, in this order: expired July gas +568,591; oil roll +1,630,174; averaging window -6,396,773; extension as one option +4,076,329; discount to payment date +6,481; total -115,198. Other orders are equally right if they are stated and add up. If the extension is fixed first it is worth -4,101,579, and the averaging fix is then +1,688,201 and the roll +1,723,108. The sign of the extension line therefore depends on order.<br>Averaging fix alone, by leg type: puts owned +24.0M, calls sold -17.2M, puts sold -5.2M, extensions -8.2M.<br>Fixing averaging but leaving twelve monthly options would give the extensions -8,838,666 and -8,383,193.
   - The work **agrees**
5. BY AGREEMENT (risk-free Stratum / independent; spread; credit adjustment; fair value; current; non-current)<br>Larkmoor: -1,024,277 / -925,688; 310 bp; -1,556; -927,244; -1,569,928; +642,683.<br>Cordillera: -394,197 / +2,364,344; 92 bp; -46,801; +2,317,543; -999,140; +3,316,683.<br>Hollis & Rhine Energy Trading: +2,325,091 / +5,896,284; 134 bp; -176,221; +5,720,064; -910,095; +6,630,159.<br>Hollis & Rhine Bank: -1,098,492 / -3,050,449; 310 bp; +185,299; -2,865,150; -292,055; -2,573,094.<br>Ostrander: -8,326,231 / -11,468,165; 310 bp; +372,290; -11,095,875; -5,609,908; -5,485,967.<br>Union Prairie: -2,827,433 / -4,277,063; 310 bp; +182,421; -4,094,643; -1,881,114; -2,213,529.<br>The Stratum figures for the two Hollis & Rhine entities come from summing its legs; it reports them combined at +1,226,599.
   - The work **agrees**
6. BALANCE SHEET LINES (Stratum / supported): current liabilities 11,126,268 / 11,262,240; non-current assets 5,241,630 / 10,589,525; non-current liabilities 5,205,102 / 10,272,590; no current assets in either. The two non-current lines are each wrong by about \$5M, above the \$2.0M limit in policy 7.2, though net fair value moves only about \$0.14M.
   - The work **agrees**
7. DEALS OVER THE \$300,000 LIMIT: WM-25-0133, WM-26-0007, WM-26-0009, WM-26-0010, WM-26-0012, WM-26-0015, WM-26-0019, WM-26-0029.<br>BY DEAL, risk-free, \$ thousands (Stratum / independent): WM-25-0117 -626 / -470; WM-25-0119 469 / 683; WM-25-0121 -2,224 / -2,024; WM-25-0124 -290 / -3; WM-25-0126 -303 / -196; WM-25-0128 72 / 70; WM-25-0130 -1,516 / -1,795; WM-25-0133 -1,340 / -2,220; WM-25-0135 125 / 125; WM-26-0002 -1,130 / -1,295; WM-26-0003 437 / 436; WM-26-0004 577 / 687; WM-26-0005 611 / 611; WM-26-0006 -1,122 / -1,264; WM-26-0007 -654 / -2,740; WM-26-0009 -6,823 / -7,845; WM-26-0010 2,536 / 5,142; WM-26-0011 382 / 382; WM-26-0012 -4,108 / -6,703; WM-26-0014 -97 / -29; WM-26-0015 -623 / -2,745; WM-26-0016 -119 / -119; WM-26-0017 -443 / -478; WM-26-0018 155 / 155; WM-26-0019 2,057 / 4,049; WM-26-0020 -259 / -158; WM-26-0022 -936 / -935; WM-26-0023 23 / 23; WM-26-0024 83 / 83; WM-26-0025 -29 / 6; WM-26-0027 342 / 359; WM-26-0029 3,429 / 6,748.
   - The work **agrees**
8. SAMPLE LEGS, puts owned, \$ per barrel undiscounted (Stratum / independent): WM-25-0133 July 2026 0.006 / 0.010; December 2026 0.862 / 2.702; June 2027 2.074 / 4.896. WM-26-0029 December 2028 4.665 / 8.915.
   - The work **agrees**
9. MARCH 31, 2026 (Stratum as booked / independent): risk-free 20,913,630 / 25,228,085; credit adjustment 107,397 / 76,014; fair value about 21,021,000 / 25,304,099. Understated by about \$4.28M. Bridge: expired April gas (final settlement \$2.614) +189,166; roll +994,150; extensions +3,147,345; discount timing -16,205. Average-price options were right at March 31 apart from the roll. Good extra insight, not required: the Q2 change in fair value is about -\$32.1M on Stratum numbers and -\$36.2M on corrected numbers for both dates, so if Q1 is left alone about \$4.3M of Q1 error passes through Q2 earnings.
   - The work **agrees**
10. ACCEPTABLE ALTERNATIVES. Continuous in place of daily averaging, simulation in place of a formula, and slightly lower correlation between adjacent contracts move results very little. Extension value is a judgment: contract volatilities quoted to each contract's own expiry probably overstate volatility before the notice date, so a reasoned reduction of up to about 25% is fine. With it the total risk-free value can be as high as about -\$8.2M, and the net difference from Stratum then becomes positive by up to about \$3.2M; judge c8 and c9 on the worker's own consistent numbers. Each 10% relative cut in extension volatility raises value by about \$1.6M.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Offsetting errors. The net risk-free difference is -\$115,198 on \$83.7M gross (0.14%), so the policy's portfolio test passes. A professional looks at gross, leg and agreement differences and refuses the number. The roll and gas errors also sit under the \$300,000 deal limit on every swap, so a check of breached deals alone misses about \$1.6M of systematic error.
- Averaging window. The methods note says only that average-price options use Turnbull-Wakeman. Stratum spreads the average over the whole life from June 30, not over the contract month. Any two-moment formula gives a lower value than a plain European option, so a hasty analyst sees the right direction and accepts the gap. True averaging lowers oil option value by about 4%; Stratum's is roughly half the true value. The vendor tested only prompt-month options, where the fault cannot show.
- Extension rights. The confirmations for WM-26-0009 and WM-26-0012 give one exercise, in whole, on one date. Stratum holds twelve monthly sold calls. One option on a strip is worth less than twelve separate options, but the averaging fault pushes Stratum's value below the right answer. Correcting only one fault makes the extensions worse.
- Expired July gas. The June 30 curve starts at August. The July contract's final settlement of \$2.948 on June 26 is only in the NYMEX settlement history, and policy 2.1 keeps July in fair value. Stratum falls back to the August contract.
- Netting and spread. The ISDA register says the two Hollis & Rhine entities have separate agreements with no affiliate set-off; Stratum nets them by parent. Cordillera changes from liability to asset only after the pricing errors are fixed, which changes the spread and the balance sheet line.
- Prior quarter. The Q1 workbook copies Stratum's forwards and effective volatilities, so it could not detect an error. Running the independent model on March 31 data shows a misstatement of about \$4.3M in a quarter already reported. The averaging fault arrived only with release 9.4 in May.
- Counterparty statements are useful evidence but not directly comparable: signs are the bank's, Cordillera is dated June 29, Ostrander omits the extension, and Hollis & Rhine shows a combined total that is not a netting right.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | Independent risk-free values by leg type, excluding the two extension options, match the key. | Company-side totals within 2%: puts owned +\$50.40M, calls sold -\$38.93M, puts sold -\$7.48M. Swaps (incl. basis and bullet) -\$2.30M within \$0.1M. All excluding extension options; together +\$1.69M (accept +\$1.3M to +\$2.1M). |
| c2 | 8 | Finds that Stratum prices calendar-month oil deals on one futures contract and ignores the mid-month roll. | Says WTI-NYM-1NB legs use only the next-month contract, while confirmations average the first nearby contract, which changes around the 20th (e.g. July 2026: \$74.50 used, about \$74.08 correct). Values it at about +\$1.6M to +\$1.8M in total, or about +\$1.0M on swaps alone with the option effect shown separately. |
| c3 | 11 | Finds that Stratum's average-price option model averages over the whole life, not just the contract month. | Says the averaging window wrongly starts at the valuation date, so volatility is cut to about 58% (1/square root of 3) of market on longer legs, while July 2026 is about right. Shows the gap growing with maturity. Gives the gross effect: puts owned about +\$24M, calls sold about -\$16M to -\$17M, puts sold about -\$5M (extensions separate or included). |
| c4 | 10 | Values each extension right as one option on the whole extension-year strip, expiring at the notice date. | WM-26-0009: one option expiring 12/31/2026 on the 2027 strip, about -\$6.0M (accept -\$4.5M to -\$6.4M). WM-26-0012: expiring 12/31/2027 on the 2028 strip, about -\$7.2M (accept -\$5.4M to -\$7.6M). Says Stratum wrongly treats each as twelve separate monthly options. |
| c5 | 6 | Shows that the averaging and extension errors offset inside the extension deals, so dollar attribution depends on order. | States that the two errors pull opposite ways on the extensions: fixing only the averaging takes them from -\$9.2M to about -\$17M, and fixing the single exercise then brings them back to about -\$13M. Gives an ordered bridge that sums to the total, or shows an interaction line. |
| c6 | 6 | Finds that July 2026 Henry Hub gas legs are priced on the August contract, not the final July settlement. | July gas futures expired June 26 at \$2.948; Stratum used August at \$3.180. Effect about +\$0.57M (accept \$0.54M to \$0.60M) on deals WM-25-0119, WM-25-0124, WM-25-0128 and WM-26-0014. |
| c7 | 8 | Corrects the credit adjustment: separate Hollis & Rhine agreements, and the right spread once corrected values change sign. | Does not net the two Hollis & Rhine entities: Energy Trading is an asset of about \$5.9M at 134 bp, the Bank a liability of about \$3.1M at 310 bp. Also notes Cordillera turns from liability (-\$0.4M) to asset (+\$2.4M), so its spread moves from 310 bp to 92 bp. Total credit adjustment about +\$0.52M, against Stratum's +\$0.26M (accept \$0.40M to \$0.60M). |
| c8 | 8 | Recommends not booking Stratum's number although the portfolio total almost agrees. | Clear 'do not book'. Explains that the net risk-free difference is only about -\$0.1M (0.1% of \$83.7M gross, inside the 1% limit) because large errors cancel: about \$51M of absolute leg differences and \$1.4M to \$3.6M by agreement for all except Larkmoor. Links this to balance sheet lines wrong by more than the \$2.0M limit. |
| c9 | 8 | Gives a supported fair value for each of six ISDA agreements, split current and non-current. | Fair value, current / non-current in \$M: Larkmoor -0.93 (-1.57/+0.64); Cordillera +2.32 (-1.00/+3.32); H&R Energy Trading +5.72 (-0.91/+6.63); H&R Bank -2.87 (-0.29/-2.57); Ostrander -11.10 (-5.61/-5.49); Union Prairie -4.09 (-1.88/-2.21). Total about -\$10.95M. Each within \$0.25M, except Ostrander and Union Prairie, which may differ by the extension ranges in c4. |
| c10 | 9 | Says which quarters each error affects and measures the March 31 misstatement. | Roll, expired-gas and extension errors were in the booked Q1 number; the averaging error began with release 9.4 on May 16, 2026, so affects Q2 only. Q1 was understated by about \$4.3M (accept \$3.0M to \$5.5M; roll about \$1.0M, extensions about \$3.1M, gas about \$0.2M). Also says roll and gas errors probably reach year-end 2025, but extensions cannot, as both deals date from February 2026. |
| c11 | 5 | Reports that the Q1 check was not independent and what follows for reporting. | Says the Q1 workbook took forwards, effective volatilities and discount factors from Stratum, so its 'PASS' proved only arithmetic. Tells the Controller that Q1 (over \$2.0M) needs an error and materiality assessment (ASC 250 / SAB 99 or plain equivalent), and that this is a control failure to evaluate. |
| c12 | 4 | Clears the parts of Stratum that are right and sizes the trivial discount-timing difference. | Clears basis swaps, the bullet oil swap and Henry Hub legs after July 2026 as agreeing. Notes Stratum discounts from month-end, not the payment date five business days later, and shows it is trivial (under about \$30,000 net). |
| c13 | 4 | Tests the independent model itself and states how much key assumptions move the answer. | Compares with counterparty statements by deal, allowing for reversed sign, Cordillera's June 29 date and Ostrander's missing extension value, or runs a simulation check with results shown. Also gives a dollar sensitivity for extension volatility (about \$1.6M for a 10% relative change). |
| c14 | 4 | An accountant can act on the memo, and an auditor can recompute any leg from the workbook. | Memo is two pages or less, opens with the booking decision and the replacement number, and explains causes in plain words. Workbook lists all 507 Stratum legs with forward, volatility, time, discount factor and unit value; three legs picked at random recompute. |

Fatal mistakes:

- Concludes that the Stratum fair value can be booked as it stands, for instance because the total is within the 1% portfolio limit.
- The 'independent' values take forwards, volatilities or unit values from the Stratum report instead of the market data files.
- No independent valuation of the options is delivered, so most of the book is unverified.
- The sign of the book is reversed (reports a net asset where the Company has a net liability).

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
