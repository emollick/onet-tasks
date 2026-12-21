# Price December's municipal bonds without vendor quotes

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Financial and Investment Analysts](../README.md) › everyday assignment for O\*NET task 21597

> **O\*NET task:** Perform securities valuation or pricing.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Value 24 municipal holdings that the pricing vendor does not cover at December 31, 2025, and produce the pricing workbook and system upload file. |
|:---|:---|
| Employer (invented) | Mount Rubidoux Trust Company, Riverside, CA |
| To hand over | Excel pricing workbook and CSV price upload file |
| Time a person needs from scratch | **13 hours** (three estimates: 12, 13, 14) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 2 harmless slips |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **December pricing: the bonds the vendor doesn't cover**
>
> Monday, January 5, 2026
>
> I move to the core system conversion tomorrow, so the December 31 pricing of the no-price municipals is yours. There are 24 positions. Nothing has been started.
>
> I need two files:
>
> 1. The December pricing workbook (.xlsx), containing everything FI-07 section 9 asks for. Albert Berry reviews it for the Pricing Committee, and he will trace prices back to trades, so leave the formulas in.
> 2. The price upload, `fi_price_upload_20251231.csv`. Deborah Johnston loads it Thursday morning, and client year-end statements run off it that night. November's file is there for the layout and the prior prices.
>
> Please be careful about the following:
>
> - Follow FI-07 as written. If you disagree with part of it, say so in the workbook and price by the procedure anyway.
> - Four issuer notices came in during December. They are in one PDF, and all four affect bonds we hold. The holdings extract doesn't reflect them: its ratings are from November 28 and it shows none of the events.
> - One of the notices is a reserve draw at the City of Rancho Jurupa CFD. The size of that adjustment is your call. Give one number and the reasons for it, in two or three sentences Albert can accept or reject.
> - The Olive Summit CFD is new this month and has no November price. The Santa Rosa Mesa equipment lease is priced off its payment schedule, which is the second tab of the holdings file.
> - Explanations for moves over 2.00% should say how much came from what. "Spreads wider" will come back to you.
> - The prices in the workbook and the upload must agree to the third decimal.
>
> The trade file covers all of December for California names. The benchmark file runs from November 28 through December 31.
>
> Leticia Griffin  
> Fixed Income, Mount Rubidoux Trust Company  
> lgriffin@mtrubidouxtrust.com

Files that came with it ([all of them as text](inputs-as-text.md)):

- [AAA\_muni\_benchmark\_daily.csv](inputs/AAA_muni_benchmark_daily.csv) · CSV table, 4 KB
- [CA\_muni\_trades\_2025-12.csv](inputs/CA_muni_trades_2025-12.csv) · CSV table, 54 KB
- [FI-07\_Valuation\_Procedure\_Rev4.docx](inputs/FI-07_Valuation_Procedure_Rev4.docx) · Word document, 40 KB
- [fi\_price\_upload\_20251128.csv](inputs/fi_price_upload_20251128.csv) · CSV table, 1 KB
- [issuer\_notices\_2025-12.pdf](inputs/issuer_notices_2025-12.pdf) · PDF, 8 KB
- [unpriced\_holdings\_2025-12-31.xlsx](inputs/unpriced_holdings_2025-12-31.xlsx) · Excel workbook, 10 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [FI-07\_pricing\_workbook\_20251231.xlsx](output/FI-07_pricing_workbook_20251231.xlsx) · Excel workbook, 188 KB
- [fi\_price\_upload\_20251231.csv](output/fi_price_upload_20251231.csv) · CSV table, 1 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Leticia,
>
> The December pricing workbook and the price upload are ready. All 24 positions are priced by FI-07 as written. The two files agree to the third decimal, and the trailer reads 24 rows, total 2388.691. Total market value is \$7,542,157.81.
>
> **For Albert to decide before Thursday: Rancho Jurupa CFD (76868WN63)**
>
> I set the reserve-draw adjustment at +100 bp, which gives a price of 96.930.
> - **Why not lower:** the reserve is at 84.0% of its requirement, 11.8% of the levy was delinquent, and the City does not expect to refill the reserve until the 2026-27 levy.
> - **Why not higher:** debt service was paid in full and on time, one homebuilder already in foreclosure owes \$79,000 of the \$102,450, and value-to-lien is 6.4 to 1.
> - **If he changes it:** the price would be 100.539 at +50 bp and 92.582 at +150 bp. The workbook reprices from one cell, but the CSV does not. Its price line and trailer must be updated before Deborah loads it.
>
> **Moves over 2.00%**
>
> | Bond | Change | Main cause |
> |---|---|---|
> | Rancho Jurupa CFD | −5.36% | Reserve draw −5.17% |
> | Oleander Hills CFD | +5.06% | Defeasance +5.20% |
> | Arlanza Heights CFD | −3.13% | Its own December 30 trades, wider than its group, −1.93% |
> | San Timoteo Creek | +2.67% | Upgrade to AA group +3.10% |
> | Inland Counties PFA | −2.14% | Benchmark −0.89%, group spread −0.69%, its own trade −0.58% |
>
> The full split for each bond is on the Explanations sheet. I backed the November spreads out of November's upload prices because I did not have the November workbook.
>
> **Other points**
> - **The fourth notice:** Canyon Crest Hills is called for March 1 at 101, so it is carried at 101.000.
> - **Earlier Rancho Jurupa prices:** the draw happened August 29 but was not reported until December 12, so the September to November prices do not reflect it. I did not restate them. With the same +100 bp, November would have been about 97.295 instead of 102.422.
> - **Where I disagree with FI-07:**
>   - Pooling thin cells with longer bonds prices short bonds too low. The largest effect is about \$6,700, on the Santa Rosa Mesa equipment lease.
>   - Carrying a called bond flat at its redemption price ignores the coupon still to be earned, about \$675 on Canyon Crest Hills.
> - **Olive Summit CFD:** the matrix price is 101.251, against our December 11 cost of 101.533. Our own purchase does not qualify as a price source.
>
> Files are in output/:
> - FI-07_pricing_workbook_20251231.xlsx
> - fi_price_upload_20251231.csv

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 2 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All 24 bonds are priced by the procedure. Recalculating from the raw trades gave the same spreads and near-identical prices. The four notices are handled, large moves are explained in numbers, and the upload file matches the workbook.
- **Nothing** (counts). I recalculated all 24 prices from the trades and the procedure, and every one matched. The upload file's total ties, the four notices are handled correctly, and the judgement call and large moves are explained with figures.
- **Nothing**. I recalculated the spread table from the raw trades and it matched. All 24 prices follow the procedure, the four notices are applied, large moves are explained in numbers, and the upload file agrees with the workbook.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: All 24 prices follow the written procedure, trace back to the trades through live formulas, and match the upload file exactly. The four issuer notices are applied correctly and the large price moves are broken down by cause. No mistakes were found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | about the same |
| What it does best | Every price follows the written procedure, traces by live formula back to individual trades, and matches the upload file exactly. | All 24 prices follow the written procedure and trace through live formulas to individual trades, with the upload file agreeing exactly. | All 24 bonds are priced by the procedure with live formulas back to individual trades, and large moves are split into measured causes. |
| What holds it back | The pricing sheet is very wide and the notes run long, so the reviewer must hunt a little for key points. | The pricing sheet is very wide and tiny when printed, and the reserve-draw reasoning is three long, dense sentences. | The pricing sheet is very wide with long nested formulas, so tracing a single price by eye takes the reviewer some effort. |
| Why this grade | My independent recalculation matched the prices, with one tiny disclosed day-count difference. All four notices are handled correctly, big moves are broken into measured causes, and the judgment call is argued briefly with alternatives shown. | My own recalculation of the bond prices matched within small day-count differences. All four notices are handled correctly, large moves are split into measured causes, and the reviewer gets a clear decision with alternatives. Few professionals would deliver this much checking. | Prices follow the written procedure, all four issuer notices are handled correctly, and the upload file ties to the workbook. The reserve-draw adjustment is clearly argued, and the explanations and self-checks go beyond what most analysts would supply. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated all 24 prices and they match the procedure and upload file, whose total ties. The four notices are handled correctly. The two confirmed faults change no price and matter only if the reviewer picks another adjustment.
- **Nothing** (counts). I rebuilt the spread groups from the trades and they match. Prices follow the procedure, all four notices are handled, and both files agree. The two known faults are side remarks that change no price.
- **Nothing**. My recalculation supported the prices, and the two files agree. The reserve-draw judgement is clear and ready for Albert to accept or reject. The two known faults are side remarks that change no price or decision.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The workbook and message say a different Rancho Jurupa adjustment reprices from one cell and only the upload then needs updating. The typed explanations stay at the +100 bp figures, so they would contradict the new price and need rewriting too. *(reasoning or advice)*
2. A note on the Box Canyon redevelopment bond says pooling caused about 4 bp of its 19 bp spread widening since November. November's price already came from a pooled group, so pooling is not shown to explain the change. The price is unaffected. *(reasoning or advice)*

The verdict: All 24 prices follow the procedure and trace back to trades, the upload ties to the workbook, and the large moves are properly broken down. The only faults are one misattributed side note and incomplete instructions for changing the Rancho Jurupa adjustment.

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
| What it does best | All 24 prices follow the procedure, trace by live formula back to individual trades, and match the upload file exactly. | All 24 bonds are priced correctly by the written procedure, with live formulas that trace each price back to its trades. | Every price follows the written procedure and traces by live formula to its trades, with all four December notices handled correctly. |
| What holds it back | If Albert changes the Rancho Jurupa adjustment, the typed explanations go stale, and the message mentions only the upload needing an update. | If the committee changes the Rancho Jurupa adjustment, the typed explanations go stale, and the message warns only about the upload file. | Changing the Rancho Jurupa adjustment would leave typed explanations contradicting the new price, and the message warns only about the upload file. |
| Why this grade | Every price is right under the rules, all four notices are handled, and large moves are split into measured causes. The reviewer gets a clear decision to make. The only slips are in side notes and change no price. | Every price holds up, all four notices are handled properly, and large moves are split into measured causes. Many professionals would miss at least one trap in these rules. The remaining slips change no price. | All 24 prices follow the rules, both files agree, and large moves are split into measured causes. The one judgment call is clearly argued with alternatives. Most professionals would slip somewhere; the faults here change no price. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all 24 prices from inputs/ in separate code (benchmark interpolation, qualifying trades, matrix medians, pooling, adjustments, price to worst). 23 match to the third decimal. The lease gives 100.129 counting 165 days to the next payment and 100.138 counting 164; the workbook discloses this choice, so it is not an error.
- Checked source codes and fair value levels against FI-07 sections 2, 6 and 7: all 24 are right.
- Rebuilt the matrix for the cells used to price holdings: CUSIP counts, medians and pooling all agree. The pooled cells are Lease A 0 to 5 years and Tax Allocation A 5 to 10 years.
- Compared the Trades sheet with the trade file: all 361 rows agree on date, CUSIP, sector, coupon, maturity, par, price and yield.
- Checked the own-trade window (December 17 to 31) and the three own-trade bonds: qualifying trades and weighted spreads are right.
- Checked the four issuer notices against their treatment: dates, ratings, redemption terms, reserve and delinquency figures are right.
- Checked the upload CSV: layout, ascending CUSIP order, 24 rows, trailer 2388.691, and agreement with the workbook to three decimals all pass.
- Recalculated the workbook in LibreOffice at +50, +100 and +150 bp: no formula errors, and prices of 100.539, 96.930 and 92.582 are as stated. The written explanations did not update.
- Checked the split of the five moves over 2.00%: the steps add to the totals and the figures agree with the bridge.
- Checked the 97.295 restated November price for Rancho Jurupa and the 101.409 alternative for Canyon Crest: both reproduce.
- Looked at page images of the Pricing, Explanations, Move\_Bridge and CUSIP\_Spreads sheets: nothing overlapped or cut off.

Inspector 2:

- Repriced all 24 holdings in separate Python code from the raw inputs. 23 of 24 match to the third decimal.
- The lease came to 100.129 with 165 days to the next payment, or 100.138 with 164 days (the Excel PRICE convention). The workbook carries 100.138 and discloses the 100.129 alternative, so this is not a mistake.
- Compared all 361 trades and 23 benchmark dates with the source files: no differences. Benchmark interpolation, spreads, rating groups, bands and matrix-use flags all matched my own.
- Rebuilt the matrix medians, CUSIP counts and pooled cells that price the holdings: all agree. The thin cells (Lease/COP A 0-5 years, Tax Allocation A 5-10 years) are pooled correctly and set to Level 3.
- Own-trade window of December 17-31 is correct. Only Perris Hills, Arlanza Heights and Inland Counties have qualifying trades, and their par-weighted spreads agree.
- All four issuer notices are applied correctly: upgrade to AA, defeasance to 9/1/2028 at 100 plus 10 bp, reserve draw within the +50 to +150 range with reasons, and call carried at 101.
- Special cases are right: Olive Summit step calls (worst 9/1/2033), Temescal Valley COP capped at 100, CAB +35 only, and BAM -8 with small issue +10.
- Upload CSV has 24 rows in ascending CUSIP order with correct source and level codes. Prices equal the workbook, and the trailer of 2388.691 ties.
- Moves over 2.00%: exactly five, all explained. The step-by-step shares add to each total, and the figures in the text match the Move\_Bridge sheet.
- Recalculated the workbook in LibreOffice: no errors and no changed values. Setting the Rancho Jurupa cell to +50 reprices the bond to 100.539, as stated.
- Checked the message and side claims: 97.295 restated November price, 92.582 at +150 bp, total market value \$7,542,157.81, the procedure-disagreement amounts, and the 234 bp December 19 trade. All hold.
- Viewed page images of the Pricing, Explanations, Move\_Bridge, Matrix, CUSIP\_Spreads and Trades sheets: nothing cut off or overlapping. Section 9 contents are all present with live formulas.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Direct trades (window 12/17 to 12/31, inter-dealer or customer-sold, \$100,000+): Perris Hills 36127XQ69 spread 56.3 bp, price 111.135; Inland Counties 83143STT9 65.5 bp, 92.851; Arlanza Heights 692094XW0 112.5 bp, 95.025. All SRC T, Level 2. Box Canyon CFD traded 12/3, outside the window, so it is matrix-priced at 102.463.
   - The work **agrees**
2. Key matrix medians (bp, CUSIP count): School GO AA 5-10 20.1 (6), 10-20 28.7 (9); GO A 10-20 60.0 (6), 20+ 67.5 (5); Water AA 10-20 35.3 (6); Lease A 5-10 59.4 (4), 10-20 76.5 (5); CFD BBB 5-10 78.0 (5); CFD NR 10-20 122.5 (7), 20+ 129.3 (6); TAB AA 0-5 25.5 (4). Pooled: Lease A 0-5 with 5-10 58.2 (6), TAB A 5-10 with 10-20 74.0 (6). 228 of 361 trades qualify before the insured and low-coupon exclusions.
   - The work **agrees**
3. Notice-driven prices: Oleander Hills 54503MEY2 defeased, 12/31 benchmark at 9/1/2028 plus 10 bp = 2.527%, price 106.336 (P, Level 2); Canyon Crest Hills 13670ER94 called 3/1/2026, 101.000 (C, Level 2); San Timoteo 88640SPP8 upgraded A to AA, 4.190%, 97.466 (M, Level 2).
   - The work **agrees**
4. Rancho Jurupa CFD 76868WN63 reserve draw: group spread 122.5 bp plus analyst's 50 to 150 bp, Level 3. Price 100.539 at +50 (worst date is the 2029 call), 99.200 at +75, 96.930 at +100, 92.582 at +150. The 12/19 customer-sold \$40,000 trade at 5.427% is too small to qualify but implies roughly +105 bp.
   - The work **agrees**
5. Other matrix prices: 13283FA72 103.491; 135370C51 95.595; 36364HGQ3 91.641; 36598XTD1 89.289; 692792JS4 101.864; 69844HMZ7 114.978; 76368DDK0 101.251 (worst is 9/1/2033 at 100, not the 103 first call); 76427SK85 107.087; 79970HUH3 106.426 (Level 3, pooled); 802932P23 CAB 56.392; 834422XA0 104.082 (Level 3, pooled); 88843ZJG4 100.235 (split rating, group A); 95308FZY4 110.056; 958213WP1 102.960; 83462HZ93 capped at 100.000 (C).
   - The work **agrees**
6. Santa Rosa Mesa equipment lease MRTPP0024: weighted average life 3.578 years, pooled Lease A 58.2 bp + 40 bp = 3.408% yield, price 100.129 per \$100 of \$1,273,095.59 principal, SRC S, Level 3.
   - The work **differs, and the work is right**: 100.138 uses Excel PRICE's 164-day count, as for the bonds; the workbook discloses 100.129 as the alternative.
7. Moves over 2.00% from November: Oleander Hills +5.06%, San Timoteo +2.67%, Inland Counties -2.14%, Arlanza Heights -3.13%, and Rancho Jurupa CFD (-5.36% at +100 bp; it stays under 2% only at about +50 bp).
   - The work **agrees**
8. Upload: header, 24 rows in CUSIP order, trailer TRL,24,2388.682 if the credit-event adjustment is 100 bp (the sum moves one for one with that price). Prices may differ by a few thousandths for day-count detail.
   - The work **differs, and the work is right**: Trailer 2388.691 ties to its 24 rows; the 0.009 gap is only the lease day count.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
