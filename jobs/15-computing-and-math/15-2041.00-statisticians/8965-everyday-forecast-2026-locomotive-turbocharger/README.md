# Forecast 2026 locomotive turbocharger failures

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Statisticians](../README.md) › everyday assignment for O\*NET task 8965

> **O\*NET task:** Adapt statistical methods to solve specific problems in many fields, such as economics, biology, and engineering.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Use turbocharger life records to forecast a railroad's 2026 unplanned failures by shop and quarter, set quantities to commit, and rank locomotives by failure risk. |
|:---|:---|
| Employer (invented) | Ozark, Delta & Gulf Railway, Shreveport, LA |
| To hand over | Completed Excel requirement form with supporting working tabs |
| Time a person needs from scratch | **28 hours** (three estimates: 26, 28, 30) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 3 harmless slips |
| The AI worked for | 32 minutes, in 2 goes: the first was broken off because the service did not answer |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Luz Perkins, Director, Statistics and Reliability <luz.perkins@odgrailway.com>  
> **To:** Dylan Hicks, Senior Statistician <dylan.hicks@odgrailway.com>  
> **Date:** Monday, January 12, 2026, 8:47 AM  
> **Subject:** FW: 2026 unplanned turbocharger requirement, Form MM-114
>
> Dylan,
>
> Please take this one. I should like Ms. Rojas to have the completed form, all four sections, by Thursday, January 22. Return it to me as the Excel workbook, with your working added as further tabs so that Finance can follow it. Please build the estimate from the life records of the individual turbochargers and not from yearly counts. Section D should be written for a reader in Supply Management.
>
> Luz Perkins
>
> ---------- Forwarded message ----------  
> **From:** Kelly Rojas, Assistant Vice President, Supply Management  
> **To:** Luz Perkins  
> **Cc:** Teresa Duncan, Chief Mechanical Officer  
> **Date:** Friday, January 9, 2026, 3:22 PM  
> **Subject:** 2026 unplanned turbocharger requirement, Form MM-114
>
> Ms. Perkins,
>
> We sign the 2026 turbocharger exchange contract on January 30 and must commit to a quantity for each turbocharger family. The 2025 commitment of 39 units was set at the three-year average. It was exhausted in the fall, and we bought eleven more units at emergency prices.
>
> May I ask your group to complete the attached Form MM-114 for 2026? We need the expected number of unplanned failures, and the quantity that gives us a 90 percent chance of not running short, by family, shop and quarter. Finance will ask how the same method would have performed for 2025, and Section B is provided for that purpose.
>
> Ms. Duncan has asked for Section C, the ranking of active locomotives by probability of failure, so that her shops may direct their inspections.
>
> The operating plan holds 2026 locomotive mileage level with 2025.
>
> Attached are the turbocharger records and Ms. Choi's notes on them, the locomotive roster, the shop program for 2025 and 2026, and the blank form.
>
> Respectfully,  
> Kelly Rojas
>
> **Attachments:**
> - LCTS_turbo_records_20260105.csv
> - LCTS_turbocharger_record_notes.docx
> - Road_locomotive_roster_20251231.xlsx
> - Shop_program_2025_and_2026.xlsx
> - MM-114_turbocharger_requirement_2026.xlsx

Files that came with it ([all of them as text](inputs-as-text.md)):

- [LCTS\_turbo\_records\_20260105.csv](inputs/LCTS_turbo_records_20260105.csv) · CSV table, 74 KB
- [LCTS\_turbocharger\_record\_notes.docx](inputs/LCTS_turbocharger_record_notes.docx) · Word document, 37 KB
- [MM-114\_turbocharger\_requirement\_2026.xlsx](inputs/MM-114_turbocharger_requirement_2026.xlsx) · Excel workbook, 9 KB
- [Road\_locomotive\_roster\_20251231.xlsx](inputs/Road_locomotive_roster_20251231.xlsx) · Excel workbook, 25 KB
- [Shop\_program\_2025\_and\_2026.xlsx](inputs/Shop_program_2025_and_2026.xlsx) · Excel workbook, 8 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [MM-114\_turbocharger\_requirement\_2026.xlsx](output/MM-114_turbocharger_requirement_2026.xlsx) · Excel workbook, 1.0 MB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Ms. Perkins,
>
> Form MM-114 is complete in all four sections, with the working in ten further tabs for Finance.
>
> **2026 requirement (Section A)**
>
> | Family | Expected failures | 90% requirement |
> |---|---|---|
> | E | 19.7 | 26 |
> | G | 21.1 | 28 |
>
> The commitment is 54 units in all. The form's system total of 50 should not be used for the contract, because the two families do not interchange. The chance that both quantities are enough is about 85 percent.
>
> **The same method for 2025 (Section B)**
> - It would have called for 26 E and 28 G. The railway used 25 of each, so the eleven emergency units would not have been needed.
> - The expected number alone was low, 40.9 against 50 used.
> - Run on each year from 2018, the 90% figure covered 14 of 16 family-years. A three-year average covered 6.
>
> **Points for Ms. Rojas**
> - **Surplus:** About 13 of the 54 units would be left over in an average year. Tab W7 shows the trade for other quantities. I had no prices, so I could not test whether 90 percent is the right target.
> - **Recent years ran high:** 2024 and 2025 together had 96 failures where the method gives 81. If 2026 runs at that level, each quantity has about a 75 percent chance of being enough, and 30 E and 32 G would be needed.
> - **New turbochargers in 2025:** 28 units bought new failed, where the method gives 14. I found no cause in the records. It is worth asking the shops.
>
> **For Ms. Duncan (Section C)**
> - The ranking uses only age, family and whether the unit is new or rebuilt, so it is a guide to inspection order.
> - The highest-ranked fifth of locomotives had 36 percent of failures over 2018 to 2025, but only 24 percent in 2025.
> - None of the 56 highest-ranked locomotives is on the 2026 shop program.
>
> **Assumptions and handling**
> - Every turbocharger fitted in 2026 is assumed to be a rebuilt exchange unit, and program slots fall at mid-month.
> - The evidence for a difference between the shops was weak, so both use the same life curves.
> - The 90% figures come from a simulation run outside Excel and pasted in. They will not update if the program changes, though the expected numbers will.
> - I left "Prepared by / date" for signature.
>
> The file is `output/MM-114_turbocharger_requirement_2026.xlsx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 3 |
| Without it | 20 minutes | 1 | 4 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. All four sections are filled in, and the order quantities of 26 and 28 are well supported and clearly explained. The known slips sit in side notes and change no decision. The name and date are added at signing.
- **Nothing** (the middle answer). The order quantities, 26 and 28 units, rest on sound curves that I refitted from the records and matched. The known slips sit in supporting notes and change no decision; the signature line is simply signed on release.
- **Nothing**. The order quantities, 26 and 28 units, are soundly built, and the form openly warns of the recent rise in failures. The faults sit in background notes and change no decision. The name and date are filled in at signing.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **15 minutes**. Recalculate the fit figure from the W9 table and quote 25.0 on 24 degrees of freedom (p about 0.41) in Section D and the W9 note, or state exactly which age groups were merged.
- **20 minutes** (counts). Recompute the fit figure from the age table, then correct it and its probability in Section D and tab W9, replacing the wrong note with any age groups merged.
- **20 minutes**. Say on the fit-tests tab which age groups were merged and why, show the sum giving 14.8 beside the unmerged 25.0 on 24, and match the form's Section D wording.

**Confirmed mistakes**

Mistakes that matter:

1. The form quotes a goodness-of-fit figure of 14.8 on 17 degrees of freedom, but the table behind it gives 25.0 on 24. Age groups were merged without saying so, so Finance cannot reproduce it. The fit is still acceptable. *(wording)*

Slips that would do no harm:

1. A note in the fit tests blames almost all the yearly misfit on two odd years and sees no steady trend. Those two give about two-thirds, and failures of new-source units have climbed against the curve since 2021. *(reasoning or advice)*
2. A note on the past-years tab gives expected failures 'with each shop fitted separately' as 13.9, 5.8, 13.0 and 8.0. Those come from one shared shop adjustment; true separate fits give about 13.5, 6.0, 13.1 and 8.0. The form does not use them. *(fact or figure)*
3. The 2025 check lists 576 locomotives as active at the end of 2024, but there were 577. Number 4148 was dropped without mention because its turbocharger was being replaced that day. The effect on the figures is negligible. *(fact or figure)*
4. The form's last line, 'Prepared by / date', holds a placeholder instead of a name and date, although the completed form was requested. *(missing)*

The verdict: The forecast is sound: 26 and 28 turbochargers for the two families, the 2025 check and the locomotive ranking all hold up when recalculated. The faults are in supporting notes, chiefly a fit statistic Finance cannot reproduce, plus an unfilled preparer line.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It turns individual turbocharger lives into a sound commitment of 26 and 28 units, correctly handling units lost before tracking began. | It builds sound life curves from individual records, handles units lost before 2014 correctly, and states a clear commitment of 26 and 28 units. | It correctly handles turbochargers lost before tracking began and gives a clear commitment of 26 and 28 units, backed by an eight-year test. |
| What holds it back | The quoted goodness-of-fit figure cannot be reproduced from its own table because age groups were merged without saying so. | The goodness-of-fit figure on the form does not match its supporting table, because age groups were merged without saying so. | The goodness-of-fit figure quoted on the form does not match the table behind it, so Finance cannot reproduce it. |
| Why this grade | All four sections are filled in, and my own refit of the records gave the same life curves. The contract quantities are sound and tested on past years. The errors found do not change any quantity. | My refit of the curves matched theirs. All four sections are usable, the 2025 check is honest and extended to eight years, and the purchase quantities are clear. The mistakes do not change any quantity. | All four sections are completed with sound quantities, honest warnings about recent high failures, and working Finance can mostly trace. The mismatched fit statistic and unsigned last line are easily fixed and change no purchase quantity. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All four sections are complete, and refitting the life curves from the raw records gave matching results. Recent high failures are plainly disclosed. The flaws sit in working-tab notes and would not change the 26 and 28 units.
- **Nothing** (counts). All four sections are complete. I refitted the life curves from the workbook's records and they matched. The faulty notes sit in backing tabs and do not change the 26 and 28 units, and the form already warns of recent high failures.
- **Nothing**. All four sections are complete, and my own refit from the raw records matched the life curves and expected failures. The confirmed faults are side notes in working tabs and would not change the 26 and 28 units.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. A note on the fit tests tab says no steady trend runs through the misfit, which comes almost wholly from two odd years. Those years make up about two-thirds, and failures of new-built units rose steadily against the curve from 2021 to 2025. *(reasoning or advice)*
2. A note on the past-years tab says the 2018 to 2024 expected figures run 0.1 to 0.3 above ones built like 2025. In early years the gap is larger, up to about 1.3 units for family G in 2018. *(fact or figure)*
3. Section D says failures do not differ by season (p = 0.56), but none of the working tabs shows that test, so Finance cannot trace the figure. *(missing)*

The verdict: The form is complete and its figures hold up when recalculated: commit to 26 E and 28 G units, with a sound 2025 check and locomotive ranking. The only faults are small ones in supporting notes, and none changes the commitment.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | about the same |
| What it does best | It gives defensible contract quantities per family from individual life records, correctly handling units lost before tracking began, and backs them with eight years of back-testing. | It correctly builds the quantities from individual turbocharger lives, allows for missing early records, and tells Supply exactly what to commit by family. | It correctly handles units already running when tracking began, then turns the fitted life curves into clear family commitments, backed by eight years of back-testing. |
| What holds it back | The 90 percent figures are pasted from an outside simulation, and the rise in new-unit failures is underplayed in a working note. | It plays down the steady recent rise in failures of new-built units, and the simulation behind the 90% figures cannot be rerun from the workbook. | It plays down the steady rise in new-built unit failures since 2021, and the pasted simulation and season test cannot be traced in Excel. |
| Why this grade | All four sections are complete and the contract quantities are sound. It warns against the misleading system total, tests itself on past years, and explains limits plainly. The confirmed slips are minor notes that change no decision. | All four sections are complete and the life curves match my own recalculation. It warns against misusing the system total, tests the method over eight years, and states its limits plainly. The slips change no decision. | Every section of the form is complete and sound. It gives quantities ready for the contract, warns against using the misleading system total, and tests the method honestly on past years. The remaining slips would not change the decision. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the life data from inputs/ (late entry at 7/1/2014, stored units cut off at stored date): 1,264 lives, 384 failures (253 F1, 131 F2) and 614 running at start all match
- Refitted the four Weibull curves for both cut-offs: shapes, lives and log likelihoods match tab W3
- Recomputed the 2026 and 2025 expected failures by family and shop: they match Sections A and B (19.7 E, 21.1 G; 20.0 and 20.9 for 2025)
- Ran my own simulation with curve error: all 35 Section A 90% figures and all 7 Section B figures match, and the chance both families are enough is 85%
- Recounted 2025 actuals by shop and the 39 + 11 = 50 reconciliation: correct
- Checked all 571 Section C rows for locomotive, serial, source, age, probability and order: correct; the first unit on the 2026 program is rank 57, as claimed
- Reran the 2018 to 2025 back-test: requirements, 14 of 16 covered, three-year averages and top-fifth hit counts (110 of 306, 12 of 50) match
- Recomputed the likelihood-ratio tests for shop, model, family and source: they match tab W9
- Recomputed the scenarios: 2023-25 source pattern gives 25/29 and the +18% level gives 30/32, as stated
- Traced the W4 formulas and form checks and looked at rendered pages of the form sections, charts and several working tabs: no error values, cut-off text or overlaps found
- Tested the explanatory notes in W9 and W10 against the data: two do not hold

Inspector 2:

- Data handling: all 1,264 lives match the CSV on serial, dates and codes. Left truncation at 7/1/2014 (614 units) and storage dates for the 17 stored units are handled correctly.
- Refit of the four Weibull curves by maximum likelihood, to end 2025 and to end 2024: shapes, lives and log likelihoods match tab W3.
- Section A expected figures rebuilt independently with program slots and replacements: E 19.7, G 21.1, system 40.8. All shop and quarter cells agree.
- 90% requirements re-simulated with and without curve error: every family, shop, quarter and year cell matches (E 26, G 28, system 50). With luck alone the family figures are 25 and 27, as stated.
- Section B: 2025 actuals (17/8/12/13), expected figures (20.0 and 20.9) and 90% figures (26 and 28) reproduced using only records through 2024 and the 2025 program as issued.
- Section C: all 571 active locomotives are listed once, with correct serial, source, shop and model. Probabilities match to 0.0006, the sort order is right, and all 24 program units are labelled correctly. The first program unit is rank 57.
- Past-years test: three-year averages by shop and the 6 of 16 coverage reproduced. Top-fifth capture of 110 of 306, and 12 of 50 in 2025, also reproduced.
- Fit tests: the likelihood ratios for family, source, shop and model, the season test (p = 0.56) and the failures by calendar year all reproduced. The age chi-square came out close to the stated figure.
- Section D and message.md: the counts, rates and percentages tested agree with the records and tabs.
- Workbook: no formula errors, form wording unchanged, links between tabs trace correctly, and the form page images I opened (A, B, the first, second and last pages of C, and D) are readable.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. 2026 expected unplanned failures, system: about 41 (39 to 43 acceptable). Life model fitted by family and source (N/X), F1 and F2 as failures, all other removals, open records and stored dates censored, conditioned on each active unit's age and on the 2026 program, with failures of replacements included (about 40.4 without them).
   - The work **agrees**
2. 2026 family commitments at 90%: family E about 26 (expected 19.9), family G about 28 (expected 21.4); one unit either way is reasonable. System 90% figure about 50 (49 to 51). Family figures come from the combined distribution, not from adding shop or quarter 90% figures.
   - The work **agrees**
3. 2026 year by shop, expected / 90%: E SHV 13.4 / 18, E MER 6.4 / 10, G SHV 12.6 / 17, G MER 8.9 / 13. Quarterly expected is nearly flat: E SHV 3.3-3.4, E MER 1.6, G SHV 3.1-3.2, G MER 2.2; quarterly 90% about 6, 3, 5-6 and 4.
   - The work **agrees**
4. Weibull fits through 12/31/2025 with entry at age on July 1, 2014 (left truncation), shape / scale in years: E new 2.95 / 16.3; E exchange 1.79 / 10.9; G new 2.33 / 19.2; G exchange 1.54 / 11.6. Based on 384 failures (105, 99, 111, 69). Ignoring the left truncation biases life upward (E new 3.50 / 17.1; family E expected 18.3 in place of 19.9).
   - The work **agrees**
5. New and exchange units have clearly different lives: pooling them drops the 2026 system forecast to about 29, far below the actual counts of 46 in 2024 and 50 in 2025.
   - The work **agrees**
6. 2025 check: actual 50 (E SHV 17, E MER 8, G SHV 12, G MER 13; E 25, G 25) against a plan of 39 (E 20, G 19). Method on records through 12/31/2024 with the 2025 program: expected about 41 (E 20, G 21), 90% about 50 (E 26, G 28), so both family quantities would have covered 2025. The shortfall came mainly from committing to an average with no allowance for chance, not from a badly wrong average.
   - The work **agrees**
7. Section C lists 571 active locomotives (17 stored and 42 retired excluded). Highest: road no. 4078, an original new unit aged 22.0 years, about 0.29; then 4180 about 0.19, 4029 about 0.18, 4071 about 0.17.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
