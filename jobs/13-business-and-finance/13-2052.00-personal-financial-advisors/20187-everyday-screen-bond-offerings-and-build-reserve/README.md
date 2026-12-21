# Screen bond offerings and build reserve ladder

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Personal Financial Advisors](../README.md) › everyday assignment for O\*NET task 20187

> **O\*NET task:** Investigate available investment opportunities to determine compatibility with client financial plans.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Screen a bond desk's offering list against a couple's financial plan and reserve guidelines, then build a six-rung ladder that funds their January withdrawals. |
|:---|:---|
| Employer (invented) | Kessling Boyd Wealth Advisors (division of Kessling Boyd LLP), Detroit, MI |
| To hand over | Excel workbook: one-page client summary, ladder detail, full offering screen |
| Time a person needs from scratch | **7.5 hours** (three estimates: 7, 7.5, 8) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 8 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> Hi Zachary,
>
> Thank you so much for taking Lori Bishop and Nathan Dunn while I'm on leave. They're lovely, and you'll like working with them. I got everything lined up for their spending reserve but ran out of days before doing the last piece, so it's yours.
>
> They sold the condo, and \$650,000 is sitting in the money market waiting to become a six-rung ladder for the January draws, 2027 through 2032. Tyler at the Northmark desk sent this morning's offering list, 70 lines. Could you work through it against their plan and the reserve guidelines, and build the ladder from what fits?
>
> Susan needs one Excel workbook for her meeting with them Thursday morning (April 16):
>
> - **A one-page summary up front** that she can print and go through with Lori and Nathan. It should show the ladder rung by rung against the draws, what it costs all in, what stays in cash, and the after-tax yield. Please also put a short answer to Nathan's question about the Wayfarer notes on that page. His email is in the folder.
> - **The ladder in detail**, with CUSIPs, face amounts, prices, accrued interest and cost, so Susan can have the trades entered once they say yes.
> - **The full screen**, every line on Tyler's list, marked as fitting or not, with the reason if not and the after-tax yield so the choices can be followed. Supervision keeps this one for the file.
>
> Please use the desk's prices as they stand. They'll be refreshed on trade day anyway.
>
> In the folder:
> - the 2026 plan update (PDF)
> - IPS Supplement B, the reserve guidelines (Word)
> - Northmark's offering list (Excel)
> - household holdings as of April 10, including outside accounts (Excel)
> - Nathan's email
>
> Thanks again, truly. I feel so much better leaving them with you.
>
> Kayla
>
> Kayla Khoury  
> Kessling Boyd Wealth Advisors, Detroit  
> Tuesday, April 14, 2026

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Bishop-Dunn\_2026\_plan\_update.pdf](inputs/Bishop-Dunn_2026_plan_update.pdf) · PDF, 8 KB
- [Bishop-Dunn\_IPS\_Supplement\_B.docx](inputs/Bishop-Dunn_IPS_Supplement_B.docx) · Word document, 39 KB
- [Bishop-Dunn\_holdings\_2026-04-10.xlsx](inputs/Bishop-Dunn_holdings_2026-04-10.xlsx) · Excel workbook, 7 KB
- [Nathan\_Dunn\_email\_2026-04-13.eml](inputs/Nathan_Dunn_email_2026-04-13.eml) · email, 1 KB
- [Northmark\_offerings\_2026-04-14.xlsx](inputs/Northmark_offerings_2026-04-14.xlsx) · Excel workbook, 17 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Bishop-Dunn\_reserve\_ladder\_2026-04-16.xlsx](output/Bishop-Dunn_reserve_ladder_2026-04-16.xlsx) · Excel workbook, 42 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Kayla, the workbook for Thursday is done. The ladder covers all six January draws for **\$635,892** including accrued interest. That leaves **\$14,108** of the \$650,000 in the money market, and the average after-tax yield is **2.88%**.
>
> | January draw | Needed | Buy (face) | Rung after-tax yield |
> |---|---|---|---|
> | 2027 | \$92,000 | Copper Harbor CD \$60,000; Federal Farm Credit \$32,000 | 2.68% |
> | 2028 | \$94,800 | Wexley County water \$50,000; Halsted Equipment Capital \$45,000 | 2.74% |
> | 2029 | \$137,600 | Bellamy Schools \$95,000; Tallgrass CD \$43,000 | 2.79% |
> | 2030 | \$100,500 | Grand Marl \$70,000; Prairie Union Power \$31,000 | 2.92% |
> | 2031 | \$103,500 | Alder County \$60,000; Maumee Fork Schools \$45,000 | 3.04% |
> | 2032 | \$71,100 | Northern Straits University \$75,000 | 3.20% |
>
> Of Tyler's 70 lines, 44 fit and 26 don't. Every rung uses the highest after-tax yields that fit, within the size and issuer limits.
>
> **Nathan's question:** the page says no to the Wayfarer notes for this money. They are unsecured and uninsured, and Wayfarer Motor Credit's bonds are rated Baa3 / BBB-. They also add to what he already has riding on Wayfarer. The extra income would be only about \$500 a year after tax. If he pushes back, the same company's own November 2026 bond yields 4.72% on Tyler's list, more than the 4.40% the notes pay.
>
> **Before orders go in**
> 1. **Ask Tyler what Halsted Equipment Capital finances.** I treated it as an equipment lender, but the list doesn't say. If it finances vehicles, it's excluded. First Palmetto's 2027 CD would replace it and lower that rung's yield by about 0.04%.
> 2. **Check that four lines are still there.** We take everything offered of Copper Harbor, Wexley, Grand Marl and Alder. The Ladder detail tab has a replacement for every line.
> 3. **Watch the settlement dates.** The bond figures assume orders are in by 3:00 pm Thursday for Friday settlement. The two CDs settle April 20 and 22.
>
> **Separate point for Susan:** Lori and Nathan's joint deposits at Lakeshore Meridian are \$486,820 against the \$500,000 FDIC limit. That rules out Lakeshore's CDs here. Interest could also push the existing balance over the limit before the cottage CD matures in February.
>
> I added a fourth tab with the tax rates, limits, FDIC math and how I read the rules. To refresh on trade day, overwrite the blue prices, yields and accrued interest on the Full screen tab. Costs, yields and rule checks update, but the fit marks, reasons and choice of lines need a fresh look.
>
> The file is `output/Bishop-Dunn_reserve_ladder_2026-04-16.xlsx`. Enjoy your leave; they're in good hands.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | 25 minutes | 1 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The recommended purchases follow the couple's rules, cover every draw and match the dealer's list. The flawed company-limit check passes this ladder correctly and would mislead only if two particular backups were both needed on trade day.
- **Nothing** (the middle answer). The ladder covers every draw, obeys the reserve rules and picks the best after-tax yields; my recalculation agreed. The weak issuer check matters only if two particular bonds both sell out, and the proposed purchases are unaffected.
- **Nothing**. The recommended purchases meet every reserve rule, match the dealer's list and cover each January draw within budget. The weak company-limit check matters only if two particular bonds sell out together; the plan itself is unaffected.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **25 minutes**. Label each security with its issuer, make the check total holdings per issuer against the right cap, test it with both Mid-Atlantic replacements, and note they cannot be combined.
- **25 minutes** (counts). Name the issuer beside each bond, make the check total holdings by company against the right cap, test it with both Mid-Atlantic swaps, and warn against using both in full.
- **30 minutes**. Tag every bond with its issuer, make the check total each company's or municipality's bonds against its cap, flag the conflicting Mid-Atlantic replacements, and test with a swap.

**Confirmed mistakes**

Mistakes that matter:

1. The issuer-limit check tests fixed cells one at a time and never totals by company. If two listed replacements, both Mid-Atlantic Beverage, are used, holdings reach \$87,000 against a \$65,000 cap and it still says Pass. It should add up each issuer. *(does not work)*

The verdict: The ladder is sound: it covers every draw, follows the reserve rules, is costed correctly and answers Nathan clearly. The one weakness is a trade-day check that could miss too much in one company if certain replacement bonds are used together.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | better |
| What it does best | It picks the highest after-tax eligible securities for every rung, avoids all the traps in the list, and gives a clear one-page client summary. | All 70 offerings are screened correctly, and each rung uses the highest after-tax yields that fit the reserve rules, with clear reasons given. | It screens all 70 lines correctly against the reserve rules and builds the highest-yielding six-rung ladder that fits, at \$635,892. |
| What holds it back | The issuer-limit check tests single positions, so using both Mid-Atlantic Beverage substitutes would breach the cap while still showing Pass. | The issuer-limit check never totals by company, so using two suggested backup bonds from one issuer could breach the cap and still show Pass. | The issuer-limit check never adds up holdings by company, so swapping in two Mid-Atlantic Beverage replacements would breach the cap and still show Pass. |
| Why this grade | The recommended ladder is correct, within every rule and ready to trade, and Nathan gets a plain, sound answer. The faulty check matters only if two particular backup bonds are both used on trade day. | The recommended ladder is right, avoids the list's many traps, and comes with a printable client page and a sound answer to Nathan. The one flaw matters only if two particular backup bonds are both needed. | The recommended ladder is right, within every limit, and ready to print and trade. Nathan gets a clear, reasoned no. The faulty check matters only if two particular backups are used together, and the proposed ladder is unaffected. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The recommended purchases follow the clients' rules, match the dealer's list and cover every draw within budget. The weak limit check matters only if two particular backup bonds are both used, and choices get re-checked on trade day anyway.
- **Nothing** (counts). The recommended purchases cover every draw, follow the couple's rules and stay within budget, and the summary prints on one page. The faulty limit check matters only if two particular backups are both needed on trade day.
- **Nothing**. The bond choices follow the clients' rules, costs match the dealer's list, and Nathan gets a clear answer. The weak limit check matters only if two particular backups are both used, and choices are re-checked on trade day anyway.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The issuer-limit check tests single positions instead of adding up each company's bonds. If two suggested replacements, both Mid-Atlantic Beverage, were used together, the total would be \$72,000 against a \$65,000 limit, yet it shows "Pass". The proposed ladder is within limits. *(does not work)*

The verdict: The ladder covers all six draws within the clients' rules at the best after-tax yields, the costs are right, and Nathan gets a clear, sound answer. The one flaw is an issuer-limit check that could miss a breach if two particular substitutes were bought together.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | better |
| Finish | about the same | about the same | about the same |
| What it does best | It screens all 70 lines correctly, catching the hidden traps, and builds the highest-yielding compliant ladder with costs that tie out. | All 70 offerings are screened correctly, including state tax, underlying ratings and deposit insurance, and the ladder uses the best-yielding eligible lines. | Screens all 70 lines correctly against tax, credit, insurance and call rules, then builds the highest-yielding compliant ladder with clear reasons. |
| What holds it back | The issuer-limit check tests single positions only, so combining two backup picks from one company could breach the limit unnoticed. | The issuer-limit check tests single positions, so two fallback purchases from one company could breach the limit and still show "Pass". | The issuer-limit check tests single positions, so using two suggested Mid-Atlantic replacements together would breach the limit while still showing "Pass". |
| Why this grade | Every purchase fits the clients' rules, the sums are right and the summary can go straight into the meeting. Backup picks and trade-day warnings go beyond what most advisors would supply; the one slip is harmless. | The purchases follow every client rule, the costs and yields hold up, and the client's question gets a clear answer. Backup choices and trade-day warnings go beyond the usual. The one flaw doesn't affect the proposed ladder. | Every draw is covered within budget and the rules, hidden traps are caught, Nathan gets a clear answer, and backups are listed. Its one flaw affects only an unlikely combination of replacements. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Built the ladder myself from Supplement B, the plan and the offering list before opening the work: same 11 lines and same face amounts in every rung.
- Recalculated principal, accrued interest and cost: \$627,719.18 + \$8,173.12 = \$635,892.30, leaving \$14,107.70. Matches.
- Recalculated after-tax yields (24% + 3.8% + 4.25%; Treasuries, Farm Credit and FHLB exempt from state tax, Fannie Mae not; out-of-state munis taxed by Michigan only): every line and the 2.88% average match.
- Compared all 70 lines in the Full screen with Northmark's list for CUSIP, coupon, maturity, price, yield, accrued, quantity, minimum, increment, call feature and settlement: no differences.
- Re-tested all 70 fit marks and reasons (underlying ratings, calls, AMT, below par, windows, issuer caps, employer and auto exclusions, FDIC room): 44 fit and 26 do not, as stated.
- Recomputed accrued interest and yield to maturity from the desk's prices: no pricing errors on the list that should have been flagged.
- FDIC: joint Lakeshore deposits are \$184,320 + \$302,500 = \$486,820, leaving \$13,180 of room. Lori's IRA CD at Copper Harbor is insured separately. Correct.
- Nathan's question: 4.40% is 2.99% after tax, about \$526 a year extra on \$186,800. Baa3 / BBB- is three notches below A3 / A-. The advice is sound and agrees with Supplement B.
- Checked each row of the replacement table one at a time: each is eligible, covers the draw and its yield is right.
- Recalculated the workbook in LibreOffice: no errors and the totals are unchanged. The summary fits one page and is readable.
- Entered two of the workbook's own replacements together: the issuer-limit check passed when it should have failed.

Inspector 2:

- Screened all 70 lines myself against Supplement B: same result, 44 fit and 26 do not, and every stated reason holds
- Matched the Full screen's list columns to Northmark's file line by line (CUSIP, coupon, maturity, price, yield, accrued, size, minimum, settlement): no differences
- Recomputed yield to maturity and accrued interest from the desk's prices: the lines bought all agree
- Checked the tax on each type: Treasury, Farm Credit and FHLB 27.8%; Fannie Mae, CDs and corporates 32.05%; Michigan munis 0%; Ohio, Texas and Illinois munis 4.25%. All correct
- Searched all one- and two-position rungs for each draw within the size, issuer and increment limits: the six rungs chosen are the highest after-tax yield in each case
- Recalculated cost: \$627,719.18 principal plus \$8,173.12 accrued is \$635,892.30, leaving \$14,107.70; average after-tax yield 2.88%. All agree
- Checked the January draws, maturity windows, \$65,000 and \$97,500 issuer limits and \$25,000 minimum: all met
- Checked FDIC coverage: Lakeshore Meridian joint deposits are \$486,820.41, leaving \$13,179.59 of room; IRA and individual accounts are correctly kept separate
- Checked the Wayfarer answer: 2.99% after tax against 2.68% and 2.74%, about \$526 a year, Baa3 / BBB- three steps below A-, \$171,063 of stock. All supported by the files
- Tested the replacement table against my own search: every substitute rung fits the rules and its yield is calculated correctly
- Changed prices and list lines and recalculated in LibreOffice: costs, yields and totals update as the message says
- Looked at all six page images: the summary fits one printed page, is readable and matches the cells
- Checked the message against the workbook: figures, settlement dates, fully taken lines and the Halsted caveat all agree

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. 44 of the 70 lines meet IPS Supplement B and 26 do not. Failing lines: 4, 36, 40, 44, 59 (maturity outside Jul-Dec 2026-2031); 19, 21, 29, 32, 59, 66 (issuer call); 24, 26 (Lakeshore Meridian CDs: joint deposits already \$486,820.41 of \$500,000 cover, leaving \$13,179.59, under the \$25,000 minimum position); 42, 47, 54 (underlying below A2/A); 55 (unrated); 39, 51 (munis below par); 48 (hospital bond for Lori's employer); 49 (AMT, housing); 50 (\$100,000 minimum exceeds the \$97,500 municipal issuer cap); 57 (only \$15,000 available); 61, 63, 64 (auto sector; 61 and 63 also BBB-/Baa3); 66, 69 (corporates below A3/A-). Line 44 is also federally taxable.
   - The work **agrees**
2. After-tax yield = YTW times: 0.722 for Treasuries, Farm Credit and Home Loan Bank debt (no Michigan tax); 0.6795 for CDs, corporates and Fannie Mae; 1.00 for Michigan tax-exempt munis; 0.9575 for out-of-state munis. Example: Maumee Fork OH 3.14% becomes 3.007%.
   - The work **agrees**
3. Best ladder by after-tax yield within the rules. 2027 draw \$92,000: \$60,000 line 23 Copper Harbor Bank NA CD 3.95% 11/20/2026 (2.68% after tax) + \$32,000 line 16 Fed Farm Credit Bks Cons Bd 4.125% 11/12/2026 (2.67% after tax); 2028 draw \$94,800: \$50,000 line 38 Wexley Cnty MI Wtr Supply Sys Rev 5% 11/01/2027 (2.74% after tax) + \$45,000 line 62 Halsted Equipment Capital Corp Sr MTN 4.35% 09/15/2027 (2.73% after tax); 2029 draw \$137,600: \$95,000 line 43 Bellamy MI Pub Schs GO UT Q-SBLF 5% 11/01/2028 (2.80% after tax) + \$43,000 line 28 Tallgrass National Bank CD 4.05% 10/23/2028 (2.75% after tax); 2030 draw \$100,500: \$70,000 line 46 Grand Marl MI Bldg Auth GO LT 5% 10/01/2029 (2.92% after tax) + \$31,000 line 67 Prairie Union Power Co 1st Mtg 4.6% 11/15/2029 (2.91% after tax); 2031 draw \$103,500: \$60,000 line 52 Alder Cnty MI GO LT Road Comm 5% 11/01/2030 (3.06% after tax) + \$45,000 line 53 Maumee Fork OH City Sch Dist GO UT 4% 12/01/2030 (3.01% after tax); 2032 draw \$71,100: \$75,000 line 58 Northern Straits Univ MI Gen Rev 4% 11/15/2031 (3.20% after tax). Near-equal substitutes within a few basis points are sound if they meet every rule.
   - The work **agrees**
4. That ladder: \$606,000 face against \$599,500 of draws; principal cost \$627,719.18 plus accrued interest \$8,173.11 = \$635,892.29 all in; \$14,107.71 of the \$650,000 stays in the money market fund. Face-weighted after-tax yield about 2.88%.
   - The work **agrees**
5. Caps that bind: Bellamy at \$95,000 (15% cap = \$97,500, \$5,000 increments), Copper Harbor CD \$60,000, Wexley \$50,000, Grand Marl \$70,000 and Alder \$60,000 by quantity offered. Corporate cap is \$65,000 per issuer. Lori's IRA CD at Copper Harbor is a separate FDIC ownership category from the joint account.
   - The work **agrees**
6. Wayfarer Direct Notes do not fit: unsecured debt of an auto finance company rated Baa3/BBB- on the desk list, excluded by sector and credit rules, no FDIC cover, no fixed maturity, rate reset weekly, and it adds to Nathan's Wayfarer pension, salary and \$171,063 of stock. 4.40% is about 2.99% after tax versus about 2.71% on the first two rungs, roughly \$525 a year on \$186,800.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
