# Evaluate four proposed Laramie County wells

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Petroleum Engineers](../README.md) › everyday assignment for O\*NET task 3579

> **O\*NET task:** Assess costs and estimate the production capabilities and economic value of oil and gas wells, to evaluate the economic viability of potential drilling sites.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build an Excel economic evaluation of four proposed horizontal oil wells and recommend, well by well, whether the company should pay its share or decline. |
|:---|:---|
| Employer (invented) | Lodgepole Cooperative Refining Association, Cheyenne, WY |
| To hand over | Excel workbook |
| Time a person needs from scratch | **27 hours** (three estimates: 24, 27, 28) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 20 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Rosemary Reed  
> **To:** Tuan Petrov  
> **Date:** Friday, December 11, 2026  
> **Subject:** Hillsdale 15-22 elections: economics for Raymond
>
> Hi Tuan,
>
> Thank you for getting the Egbert work wrapped up so quickly. I hope you have something nice planned for the weekend.
>
> Chalk Bluffs has proposed four wells in the Hillsdale 15-22 DSU, three Codell and one Niobrara B, and we need to decide on each one: participate or go non-consent. Could you run the economics and give me a recommendation well by well? Raymond Rice is signing the elections and I'm sitting down with him on Monday the 21st, so I'd love to have it by Thursday, December 17.
>
> What I need is one Excel workbook (.xlsx):
>
> - A front page for Raymond that prints on one sheet. For each well: your recommended election and the reason in a line or two, gross and net cost, EUR, IRR, PV10, PV10 to capital, payout and breakeven WTI. Please also show what we would be left with if we go non-consent.
> - Behind it, your type curves for the two benches, the check of the AFEs against what we have actually been billed on past wells, the differentials and operating costs you used, the monthly cash flow for each well, and the standard sensitivities.
>
> Please keep the formulas live from the inputs through to the front page. Raymond always asks "what if oil is at 55?" and I'd like to change the price while he's sitting there.
>
> Tiffany's Q4 basis covers the price deck, forecast rules and hurdles. Piotr pulled the offset wells and has been through the logs. He's comfortable that the offsets are a fair comparison for both benches. Willie's operating statements and billing history are attached, along with Folake's note on our interest and the dates.
>
> Thanks so much, Tuan. I really appreciate it.
>
> Rosemary
>
> Rosemary Reed  
> Manager, Non-Operated Assets  
> Lodgepole Cooperative Refining Association, Cheyenne

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Evaluation\_Basis\_Q4-2026.docx](inputs/Evaluation_Basis_Q4-2026.docx) · Word document, 38 KB
- [Hillsdale\_15-22\_Well\_Proposal\_and\_AFEs.pdf](inputs/Hillsdale_15-22_Well_Proposal_and_AFEs.pdf) · PDF, 26 KB
- [LOS\_Egbert\_4-9\_Oct25-Sep26.xlsx](inputs/LOS_Egbert_4-9_Oct25-Sep26.xlsx) · Excel workbook, 15 KB
- [Land\_Email\_Hillsdale\_Interest.eml](inputs/Land_Email_Hillsdale_Interest.eml) · email, 2 KB
- [Offset\_Production\_thru\_2026-09.csv](inputs/Offset_Production_thru_2026-09.csv) · CSV table, 40 KB
- [Offset\_Well\_Headers.xlsx](inputs/Offset_Well_Headers.xlsx) · Excel workbook, 7 KB
- [Well\_Cost\_History\_JIB.xlsx](inputs/Well_Cost_History_JIB.xlsx) · Excel workbook, 8 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Hillsdale\_15-22\_Election\_Economics.xlsx](output/Hillsdale_15-22_Election_Economics.xlsx) · Excel workbook, 1.8 MB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Rosemary,
>
> The Hillsdale workbook is ready. I recommend we participate in the three Codell wells and go non-consent on the Niobrara B. That commits us to \$2.69 million net at AFE cost.
>
> | Well | Election | Our cost | Oil EUR (gross) | IRR | PV10 | PV10/capital | Payout | Breakeven WTI |
> |---|---|---|---|---|---|---|---|---|
> | 1CH | Participate | \$975,969 | 498 Mbbl | 30% | \$470,000 | 0.50 | 2.3 yr | \$47.78 |
> | 2CH | Participate | \$927,450 | 498 Mbbl | 33% | \$517,000 | 0.58 | 2.1 yr | \$46.05 |
> | 3CH | Participate | \$782,131 | 361 Mbbl | 25% | \$261,000 | 0.35 | 2.8 yr | \$51.99 |
> | 4NH (Niobrara B) | Non-consent | \$926,531 | 300 Mbbl | 9% | –\$12,000 | –0.01 | 5.1 yr | \$65.26 |
>
> Tiffany's hurdles are a 15% IRR and 0.15 PV10/capital. PV10 on all three Codell wells stays positive in the Low price and Overrun cases.
>
> **If we go non-consent:** we would be left with nothing from any of the four wells at Base prices, because the penalty is never fully recovered. We keep the leases and our rights in later wells.
>
> **If Raymond asks about \$55:** on the front page, set the price case to Flat and the price to 55.
> - The 1CH and 2CH still clear both hurdles.
> - The 3CH does not. Its PV10 is still positive at \$61,000, but its IRR falls to 13.5%. It needs about \$57 flat.
> - The recommended elections stay at the Base deck, as the Q4 basis requires. The "clears both hurdles" line moves with the price.
>
> **Worth knowing before the 21st**
> - **The 4NH is the closer call.** It needs volumes about 14% above the type curve to pass. Two of the four Niobrara offsets, including Wallis 13-24 1NH, are running about 12% above it.
> - **AFEs look light.** Chalk Bluffs has overrun all four of our closed wells, by 5.2% on average. Our closest closed wells cost 7% to 12% more than these AFEs. The Codell wells can absorb that; the 3CH has the least room, at 17%.
> - **Well spacing is a question for Piotr.** The plat puts the Codell laterals roughly 1,400 to 1,900 ft apart, and the offset file doesn't give spacing. Is that tighter than the offsets? If volumes came in 20% low, the 3CH would miss the hurdles.
>
> **Using the workbook**
> - Everything runs live from the inputs except the type curve fits, which are typed in. If you change which offsets are used, the curves need refitting.
> - I used the two Egbert statements for all four wells, since we have none for a Niobrara B well.
> - I checked it in LibreOffice, not Excel, so please open it and try the price switch once before the meeting.
>
> **Deadline:** Folake wants the signed elections mailed by Tuesday, December 29. Please have Raymond mark the 4NH as declined rather than leave it blank, and sign the three Codell AFEs.
>
> Tuan
>
> Files are in /work/output:
> - Hillsdale_15-22_Election_Economics.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All four recommendations follow the company's rules, the figures match the source papers, and changing the oil price works live. The \$57 is only a rounded \$57.46, shown exactly lower on the same page, and changes no decision.
- **Nothing** (counts). The recommendations follow company rules, costs and interests match the source papers, and changing the oil price updates the front page correctly. The rounded \$57 threshold changes no decision; the exact \$57.46 is on the same page.
- **Nothing**. The recommendations follow company rules, inputs match the source files, and the oil price can be changed live. The 3CH's \$57 is only a rounding of \$57.46, printed on the same page, and changes no decision.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The front page's reason for the 3CH says it needs \$57 flat oil to clear the hurdles. The threshold is \$57.46, and at \$57 the workbook itself shows the well failing. The exact figure is printed lower on the same page. *(fact or figure)*

The verdict: The workbook gives sound, well-supported elections: join the three Codell wells and decline the Niobrara well. Its oil price switch works through to the front page. The only fault found is a rounded oil price in the 3CH reason that slightly understates the threshold.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | Changing the oil price updates each well's returns on a one-page front sheet, while the recommended elections stay tied to the company's base-price rules. | A live one-page decision sheet: type in \$55 oil and every well's returns, payout and non-consent result recalculate correctly while the recommendation stays fixed. | A live, self-checking model follows the company's evaluation rules exactly and puts a clear election for each well on one printable page. |
| What holds it back | The front page is dense, and its rounded \$57 hurdle price for the 3CH well sits slightly below the true \$57.46. | The front page is dense, and its 3CH reason rounds the needed oil price to \$57, where the well actually just misses. | The front page is dense, rounds the 3CH price threshold to \$57, and leaves the well-spacing caution on a back tab. |
| Why this grade | It follows the company's evaluation rules closely, gives a clear choice on each well, and answers the \$55 oil question live. It also flags cost overruns, shared battery costs and well spacing. The only confirmed slip is rounding. | It answers every request with sound numbers, follows the company's rules, and recalculates live when the oil price changes. It also flags useful risks, such as shared battery cost and well spacing. The only slip is a harmless rounding. | The recommendations are sound and traceable. Switching oil to \$55 updates the front page correctly. It adds useful cost, volume and non-consent context many professionals would omit, and the only confirmed slip is a harmless rounding. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The recommendations follow company rules, the forecasts could be reproduced and the live oil-price switch works. The \$57 figure is only rounding; the front page also shows the exact \$57.46, so no decision changes.
- **Nothing** (counts). An independent rebuild gave matching results and the same four decisions, and the live price switch works. The \$57 wording is just rounding; the front page also shows the exact \$57.46, so no decision changes.
- **Nothing**. The recommendations follow the company's rules, figures match the source files, and the oil price switch works. The "about \$57" wording is slight rounding; the same front page shows \$57.46, and no election changes.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The front page and message say the 3CH well needs about \$57 oil to pass the company's return tests. At \$57 the workbook itself shows it failing; the true figure is \$57.46, so the text should say \$57.46 or \$58. *(fact or figure)*

The verdict: The four recommendations are sound, the figures trace to the source files, and the live oil-price switch works. The only fault is a small one: the price the 3CH well needs is rounded down to \$57, where it just fails.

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
| What it does best | The live model follows the company's rules exactly and answers Raymond's \$55 oil question on the front page, well by well. | A fully live model follows the company's rules exactly and gives a clear, correct election for each well, with the \$55 oil question already answered. | A live one-page summary gives a sound decision on each well, with a price switch that answers Raymond's "what if oil is at 55?" directly. |
| What holds it back | The front page is dense, and it rounds the 3CH hurdle price to \$57 when the workbook shows \$57.46. | The front page is dense, and it rounds the 3CH's required oil price to \$57, where the workbook itself shows the well just failing. | The 3CH's hurdle price is rounded down to \$57 when it needs \$57.46, and the curve fits must be redone by hand if offsets change. |
| Why this grade | All four recommendations are sound and traceable, and the price switch works when tested. It also flags light cost estimates, well spacing and the close call on the fourth well. The only confirmed slip is a harmless rounding. | Every item requested is there, the numbers hold up, and the price switch works live. It also warns about light cost estimates, well spacing and the mailing deadline. The only confirmed slip is a harmless rounding. | It follows the company's rules, reaches supportable decisions on all four wells and shows how much room each has. It also flags light cost estimates and well spacing. The only confirmed slip is a harmless rounding. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the Codell and Niobrara B type curves from the raw CSV (same screen, curtailed months removed, at least 3 wells per month). My qi, Di and b match the typed values to rounding: 73.12/0.2067/1.115 and 51.48/0.1933/0.978.
- Wrote an independent monthly cash flow for all four wells. PV10 (\$470k/\$518k/\$262k/-\$11k), IRR (29.6/33.4/24.6/9.4%), EUR and breakeven WTI all agree with the workbook.
- Recalculated the workbook in LibreOffice at Base, Low, High and flat \$40, \$55, \$57, \$57.46, \$65.26, \$73, \$90 and \$110. There were no formula errors, and the message's \$55 figures (3CH \$61k PV10, 13.5% IRR) are right.
- Tested the non-consent logic at high prices. The penalty pays out and the interest comes back when it should; at Base it never does, as stated.
- AFE columns, totals and our share tie to the PDF forms. NRI of 0.10050781 rebuilds from the two leases. Spud and frac months are correct.
- All 712 production rows match the CSV. The Egbert 12-month oil totals match the LOS, and the differentials and operating costs follow the Q4 basis.
- The overrun factor of 1.052 uses the four closed Chalk Bluffs wells and correctly leaves out the open Wallis 4CH and the Ogallala wells.
- Plat spacing measured from the PDF drawing is 1,919 ft and 1,402 ft, which matches the message.
- Checked the cost room (3CH +17%) and the volume room (3CH -13%, 4NH +14%) by changing inputs. Both hold.
- The front page prints on one landscape sheet and is readable. All requested items are present.

Inspector 2:

- Offset data: all 712 production rows match the state file. Meinzer (480 lb/ft) and Wallis 4CH (7 months on) are correctly screened out, and the curtailed and shut-in months are left out.
- Type curves: my own least-squares fit gave Codell 73.1 / 0.2067 / 1.115 and Niobrara B 51.5 / 0.1933 / 0.978, the same as the workbook.
- Independent monthly cash flow model: PV10 of \$470k, \$518k, \$262k and -\$11k, with IRRs of 29.6%, 33.4%, 24.6% and 9.4%. Payouts also match, and breakevens agree within about \$0.03.
- Sensitivities: Low, High, EUR +/-20% and Overrun cases all reproduced within about \$600 of PV10.
- AFEs, WI and NRI: columns tie to the forms and the letter, and the NRI rebuilds to 0.10050781 from the two leases.
- Overrun factor: 1.052 is the average of the four closed Chalk Bluffs wells, with the open Wallis 4CH correctly excluded.
- Operating statement factors: differentials, yields, gathering cost, chemical, water and fixed cost including workovers all trace to the two Egbert statements.
- Non-consent: the 300% / 100% penalty is computed correctly and is never recovered at Base prices. It pays back properly when the price is raised to \$95.
- Live price switch recalculated in LibreOffice at Flat 55, Flat 95 and High: the front page moves correctly. At \$55 the 3CH shows 13.5% IRR and \$61k PV10, as the message says.
- Changed an AFE cost and a first sales date: both flow through to the front page.
- Formula consistency: no hard-coded or broken rows in the four cash flow tabs or the sensitivity workings.
- Plat spacing: scaled at about 1,930 ft and 1,390 ft between Codell laterals, which matches the note.
- Layout: the front page prints on one sheet, and the main tabs and charts I viewed are readable.
- Dates and election instructions match the land email and the proposal letter.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Elections: participate in 1CH, 2CH and 3CH; non-consent on 4NH. The three Codell wells clear both hurdles (15% IRR and 0.15 PV10/PV capital). The Niobrara B well has about 9% IRR (8 to 10% across reasonable fits) and PV10 near zero or slightly negative, so it fails both.
   - The work **agrees**
2. Capital: AFE gross \$7,807,750 / \$7,419,600 / \$6,257,050 / \$7,412,250 for 1CH / 2CH / 3CH / 4NH, total \$28,896,650. At 12.5% WI, net \$975,969 / \$927,450 / \$782,131 / \$926,531; the three recommended wells total about \$2.686 million net.
   - The work **agrees**
3. Type curves: Codell averages six wells (Meinzer 11-2H excluded for 480 lb/ft proppant, Wallis 13-24 4CH for only 7 months); Niobrara B averages four. Fitted EUR to the economic limit is about 51 MBO per 1,000 ft Codell and about 32 MBO Niobrara B, giving gross oil EUR near 490 MBO (1CH, 2CH), 355 MBO (3CH) and 310 MBO (4NH), each within roughly 7%.
   - The work **agrees**
4. Base economics net to Lodgepole (monthly, mid-month, 10%, from January 1, 2027): 1CH PV10 about \$446K, IRR 29%, ratio 0.48; 2CH \$493K, 32%, 0.55; 3CH \$243K, 24%, 0.33; 4NH -\$12K, 9%, about 0. Payout is about 28, 26, 34 and 65 months from first sales. Curve-fit choices move PV10 by about \$35K or less.
   - The work **agrees**
5. Breakeven flat WTI at PV10 = 0 with Henry Hub at Base: about \$48 (1CH), \$47 (2CH), \$53 (3CH) and \$65 (4NH), each plus or minus about \$1.
   - The work **agrees**
6. Operating inputs from the two Egbert statements for October 2025 to September 2026: oil differential about -\$5.23/bbl, gas -\$0.89, NGL 29.1% of WTI, residue yield 75.8%, NGL 95 bbl/MMcf, gathering and processing \$1.55/Mcf, fixed cost about \$10,541 per well-month including averaged workover, chemicals \$0.65/bbl oil, water \$1.85/bbl. Taxes 12.75%; NRI 0.10050781.
   - The work **agrees**
7. AFE check: Chalk Bluffs' four closed wells ran 1.066, 1.050, 1.049 and 1.045 times AFE, average 1.052 (Wallis 4CH is still open and left out). New AFEs at \$770 to \$875/ft sit at or below past actuals of \$782 to \$962/ft. With the overrun, PV10 is about \$397K / \$447K / \$204K / -\$58K, so no election changes.
   - The work **agrees**
8. Low price (-\$10) PV10 is about \$173K / \$221K / \$42K / -\$194K; High is about \$719K / \$766K / \$445K / \$171K. Non-consent value is zero on every well: lifetime net operating cash from the relinquished interest recovers only about 77% / 81% / 68% / 48% of the 300%/100% penalty in the Base case, so the interest never comes back.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
