# Decide whether the hydrotreater reaches October

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Chemical Engineers](../README.md) › demanding assignment for O\*NET task 20955

> **O\*NET task:** Monitor and analyze data from processes and experiments.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Analyze 14 months of re-refinery hydrotreater data, find what will stop the run and when, and recommend how to operate until the October turnaround. |
|:---|:---|
| Employer (invented) | Fall Creek Re-Refining, Indianapolis, IN |
| To hand over | Word memo of up to three pages and an Excel workbook |
| Time a person needs from scratch | **42 hours** (three estimates: 40, 42, 42) |
| Left for a person after the AI | **70 minutes**, so 97.2% of a person's time is saved (three judges: 42 minutes, 70 minutes, 80 minutes) |
| Mistakes that matter | **5**, and 2 harmless slips |
| The AI worked for | 30 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Yolanda Welch  
> **To:** Process Engineering  
> **Date:** Wednesday, May 13, 2026, 8:47 AM  
> **Subject:** HT-301, how long have we got?
>
> Morning! Sorry, this is going to come out in a jumble, I'm between the budget thing and a truck rack thing.
>
> Short version: I need to know whether the hydrotreater gets to October 5. Carrick says no and wants us down August 31. Russell says it would run two more years and wants to slide the turnaround to March. Karen has the summer sold. They can't all be right, and Lauren wants one answer from us at the Thursday meeting on the 21st.
>
> So could you go through the whole cycle properly, March 2025 to yesterday, and tell us what's happening to the unit, what is really going to stop us and roughly when if we run Karen's plan as written? Then what we should run instead, if anything: rate, temperature, gas, feed, whatever matters, from now to the turnaround. Real numbers please, the board operators will want something they can set. And if the turnaround date, the scope or anything on Guadalupe's order list needs to change, say so and by when.
>
> Two things back from you:
>
> 1. A memo to Lauren, Word, three pages at the most including charts. She ran a plant but not this one, so plain English up front and the engineering after. Russell will read every line, and I'll probably forward it to Luis at Carrick too, so where you disagree with them show why.
> 2. The Excel workbook behind it. Use the Carrick TB-114 method for normalizing so we're all talking about the same number. Nadia is going to keep it going every week after this, so she needs to be able to drop new data in and see the trend move.
>
> Everything I could find is in the folder: the PI export, lab results, the charge lot log, shift log, data sheet, the Carrick letter and bulletin, the sales spec, Karen's plan, the turnaround scope and a couple of emails. If something can't be settled from what's there, make your best call and tell me how sure you are.
>
> Oh, and I'm in Columbus Monday and Tuesday so I won't be much use for questions. I'll read it Wednesday night.
>
> Thank you!! You're saving me here.
>
> Yolanda
>
> Yolanda Welch  
> Technical Manager, Fall Creek Re-Refining  
> yolanda.welch@fallcreekrerefining.com

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Carrick\_TB-114\_activity\_normalization.pdf](inputs/Carrick_TB-114_activity_normalization.pdf) · PDF, 39 KB
- [Carrick\_letter\_cycle\_4\_review\_2026-05-04.pdf](inputs/Carrick_letter_cycle_4_review_2026-05-04.pdf) · PDF, 70 KB
- [FC-150N\_sales\_specification\_rev5.pdf](inputs/FC-150N_sales_specification_rev5.pdf) · PDF, 37 KB
- [HT301\_PI\_export\_2025-03-10\_to\_2026-05-12.csv](inputs/HT301_PI_export_2025-03-10_to_2026-05-12.csv) · CSV table, 779 KB
- [HT301\_charge\_lot\_log.xlsx](inputs/HT301_charge_lot_log.xlsx) · Excel workbook, 11 KB
- [HT301\_shift\_log\_export.txt](inputs/HT301_shift_log_export.txt) · text, 21 KB
- [HT301\_unit\_data\_sheet\_rev6.pdf](inputs/HT301_unit_data_sheet_rev6.pdf) · PDF, 40 KB
- [LIMS\_HT301\_product\_results.xlsx](inputs/LIMS_HT301_product_results.xlsx) · Excel workbook, 49 KB
- [RE\_October\_turnaround\_and\_the\_hydrotreater.eml](inputs/RE_October_turnaround_and_the_hydrotreater.eml) · email, 2 KB
- [Saturates\_method\_change.eml](inputs/Saturates_method_change.eml) · email, 1 KB
- [Summer\_2026\_charge\_and\_sales\_plan.xlsx](inputs/Summer_2026_charge_and_sales_plan.xlsx) · Excel workbook, 10 KB
- [TA2026\_HT-301\_scope\_rev2.docx](inputs/TA2026_HT-301_scope_rev2.docx) · Word document, 37 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [HT-301\_cycle4\_activity\_workbook.xlsx](output/HT-301_cycle4_activity_workbook.xlsx) · Excel workbook, 1.7 MB
- [HT-301\_memo\_to\_Lauren.docx](output/HT-301_memo_to_Lauren.docx) · Word document, 316 KB

HT-301\_memo\_to\_Lauren.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="HT-301_memo_to_Lauren.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="HT-301_memo_to_Lauren.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Yolanda,
>
> I've done the memo to Lauren (three pages, two charts) and the workbook behind it. **October 5 holds, but not on Karen's plan as written.**
>
> - **What stops us:** saturates, not temperature. On rev 3 we drop under the 90.0% minimum around July 1 (likely range June 10 to July 22). The 720 °F limit isn't reached until about December.
> - **Why nobody has seen it:** since February 2 the lab has used a test that reads 0.9 higher than the one our spec names. Today's 92.1 is really 91.2. Nothing tested so far has been under 90.0.
> - **What to run from May 22:**
>   - Hold the R-302 inlet at 652 °F and stop trimming for sulfur.
>   - Put the purge back to 62 Mscf/d.
>   - Keep the generator-engine oil (GEN) out of the feed.
>   - Charge 1,060 bbl/d from June 1.
>   - This covers contract sales through October 4 and gives up about 14,400 bbl of spot.
> - **Carrick:** their 7.2 °F a month comes from drawing one line through the January trip. They are right that the guard bed is finished.
> - **Russell:** March fails on saturates, temperature and guard pressure drop at plan rates.
> - **Order list:** add fresh NV-812 for R-302 bed 1, at \$84,600 and not in the budget. Order by May 29; July 3 is the last safe date.
>
> **Before you forward it**
> - **October supply gap:** contract sales during the 19-day outage look about 7,700 bbl short under any plan. That uses Karen's "maybe 9,000 bbl" in tank, so she should see it before the 21st.
> - **Purge cut:** the log has your name and Karen's on the November cut. The memo says it cost us about 0.8 points of saturates.
> - **Luis:** the memo names our customers' supply gap and criticizes his letter, so you may want to trim his copy.
> - **Lauren's surname** isn't in the folder, so the "To" line needs it.
>
> **How sure I am**
> - About 90% that we reach October 5 on these settings.
> - About 75% on the July date, because it runs the model hotter than we have operated.
> - That silicon sits mostly in bed 1 and survives regeneration is general experience, not something in our records. The memo asks for a test on bed 2 before it ships.
>
> For Nadia, the steps are on the Read_me tab. I tested it by adding three weeks of made-up data, and the trend and forecast moved as they should. The saturates model constants are fitted outside the workbook, and a check on the Summary tab flags when they need refitting.
>
> Files are in output/:
> - HT-301_memo_to_Lauren.docx
> - HT-301_cycle4_activity_workbook.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **42 minutes**. The main answer, operating settings and workbook are sound and usable. But a few statements would mislead the meeting or be picked apart by Russell and Carrick, and one contractor booking problem is missed. All are short text corrections.
  - Add to the turnaround table that the catalyst crew's booking ends 19 October, the day reloading starts, so Guadalupe must extend it now. (6 minutes)
  - Correct the claim that keeping gas-engine oil lasts only to mid-October; at the recommended fixed temperature it is late December, so rest the case on silicon damage. (15 minutes)
  - Replace "safe" for contract sales: July and August have almost no spare output, and the fallback rate falls about 45 barrels a day short, bringing a penalty. (10 minutes)
  - Take the November hydrogen cut out of the causes of the normalized temperature rise, and describe it separately as a loss of product quality. (8 minutes)
  - Reword the line saying Carrick is right that the guard bed is finished; their letter never says so, and Luis may receive this memo. (3 minutes)
- **70 minutes** (counts). The main answer, settings and catalyst order are sound and well supported. But the memo overstates how safe contract deliveries are, misses a crew booking clash, and contains claims Russell and Carrick could rightly challenge.
  - Say that contract sales have almost no spare output in July and August, and that the fallback cut to 1,010 falls short and brings a penalty. (15 minutes)
  - Add to the turnaround table that the catalyst crew's booking ends the day the main reactor reload starts, so Guadalupe must extend it now. (10 minutes)
  - Correct the claim that keeping gas-engine oil lasts only to 15 October; at the recommended temperature setting it is late December, so rest the case on silicon damage. (20 minutes)
  - State that the recommended plan also adds about 2,060 barrels to the feed tanks, and say how they will be drawn down before the outage. (20 minutes)
  - Reword the line saying Carrick is right that the guard bed is finished; that is our finding, and their letter never says it. (5 minutes)
- **80 minutes**. The main answer, operating settings and workbook are sound and usable. But a few statements would mislead operators, the turnaround planner or Carrick, and Russell will check every line, so they need correcting before the memo goes out.
  - Say contract sales are covered by only about 3.5 barrels a day in July and August, and that the fallback cut to 1,010 falls short and brings a penalty. (15 minutes)
  - Add to the turnaround table that the catalyst crew's booking ends the day the main reactor reload starts, so it must be extended now, with a name and date. (10 minutes)
  - Correct the claim that keeping gas-engine oil in the feed lasts only to mid-October; at the recommended fixed temperature it is late December, so restate the reason for removing it. (20 minutes)
  - Say the recommended plan also adds about 2,060 barrels to the feed tanks, and set out how they will be emptied before the outage. (20 minutes)
  - Take the November hydrogen purge cut off the list of causes of the normalized temperature rise, and describe it separately as a loss of product quality. (10 minutes)
  - Stop saying Carrick found the guard bed finished; present it as our own finding, in the memo and before anything goes to Luis. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The memo calls contract sales "safe", but July and August output beats firm volume by only 3.5 barrels a day. Its fallback of cutting to 1,010 falls about 45 a day short, which carries a penalty the memo never mentions. *(reasoning or advice)*
2. The memo says the turnaround dates need no change. The catalyst handling crew is booked for 16 days from 4 October, so it finishes on 19 October, the day the main reactor reload starts. The booking needs extending. *(missing)*
3. The memo says keeping the gas-engine oil in the feed lasts only to about 15 October. That assumes operators still chase the old sulfur target. On the memo's own temperature setting, its workbook gives late December, so the case is overstated. *(reasoning or advice)*
4. The memo lists the November hydrogen purge cut among four causes of the rise in normalized temperature. That measure already corrects for hydrogen pressure, and the workbook shows no jump then. Only aging, the trip and silicon raised it. *(reasoning or advice)*
5. The memo says feed tanks must be nearly empty before the outage and that the sales plan fills them instead. Its own recommended plan also adds about 2,060 barrels, which it does not say, and it gives no drawdown plan. *(missing)*

Slips that would do no harm:

1. The memo says Carrick is right that the guard bed is finished. Carrick's letter never says so; it only recommends new guard catalyst as part of a full change. The finding is the memo's own. *(fact or figure)*
2. Both tables give today's product sulfur as 100 mg/kg. That is the control target; lab results for the past week average about 106. *(fact or figure)*

The verdict: The main answer is sound: keep 5 October, change how the unit runs, and order the top-bed catalyst. The memo is clear and well supported, but it overstates how safe contract deliveries are, misses a crew booking clash and misexplains two technical points.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | about the same |
| Finish | about the same | better | better |
| What it does best | It finds that product saturates, hidden by a lab method change, is the real limit, and gives operators exact settings to reach October 5. | It finds that product saturates, hidden by a lab method change, will stop the unit first, and turns that into settings operators can use. | It finds that saturates, hidden by a lab method change, stop the unit around 1 July, and gives operators settings that reach 5 October. |
| What holds it back | It calls contract barrels safe on a 3.5 barrel-a-day margin and misses that the catalyst crew booking ends the day the reload starts. | It calls contract sales safe on a margin of 3.5 barrels a day, and misses that the catalyst crew leaves as the main reload starts. | It calls contract barrels safe on a 3.5 barrel-a-day margin and misses that the catalyst crew's booking ends as the main reload starts. |
| Why this grade | It answers the date question correctly, shows why both Carrick and Russell are wrong, and gives usable settings, order deadlines and a live workbook. The thin sales margin and crew booking need fixing, but the main advice stands. | It answers every question, shows with data why Carrick and Russell are both wrong, and gives workable settings, order dates and a live workbook. The thin sales margin and crew booking need fixing, but the main advice stands. | It gives one well-proven answer, shows why Carrick and Russell are wrong, and supplies usable settings, order dates and a live workbook. The thin sales margin and crew booking need correcting, but the main advice stands. |

<details>
<summary>1 report that did not hold when checked</summary>

- The list of what each change buys alone gives only GEN out (9 July) and 1,060 bbl/d (24 July). It leaves out the strongest single change, which is to stop trimming for sulfur, although the author had run a version of it. The reader cannot see that the temperature hold, which costs nothing, does the most.
  - Dropped: The memo gives two examples, not a full list, and 'one alone buys weeks' still holds at 21 August. Leaving out a third example is not an error.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- TB-114 worked check: kobs 0.0855, kref 0.0978 and 656.6 °F reproduced. WABT weights, H2 partial pressure and exclusion of TI-3022B are right.
- PI\_data and LIMS\_data tabs compared with inputs cell by cell: no differences. Rejected sulfur results are skipped.
- Daily tab formulas: consistent down every column. Full LibreOffice recalculation gives the issued values.
- Forecast rebuilt independently in Python: Karen plan falls under 90.0 on 1 July and reaches 720 °F on 2 Dec. Recommended plan gives 91.23% saturates and 161 mg/kg S on 4 Oct. All match.
- Carrick 7.2 °F/month reproduced (7.17). With a step at the trip it is 0.5 and 1.8 °F/month. Matches the memo.
- D7419 minus D2007 offset is 0.90 from the 12 pairs. Lowest converted result is 90.8, so 'nothing under 90.0' is true.
- September and April +12 °F runs and the February-March purge test: the memo's changes in saturates are confirmed.
- Guard silicon: about 466 lb charged by 29-30 March against a TB-114 capacity of about 472 lb. Confirmed.
- Hydrogen: 445 Mscf/d at 1,060 bbl/d and 487 at 1,180 with purge at 62, against a 455 contract. Confirmed.
- Order dates: quote lapses 3 July, catalyst needed on site Fri 16 Oct, regeneration slot ends Sat 17 Oct. All correct.
- Added three weeks of invented PI, LIMS and lot data: trend, dates and checks updated properly.
- Ran extra cases through the What-if plan: GEN kept in with the inlet held at 652, and Karen's rates with the inlet held. The first contradicts the memo.
- Outage gap (7,719 bbl), spot given up (14,424 bbl) and purge cost (about \$65,000) recomputed: correct.
- Memo page images: three pages, charts and tables readable.

Inspector 2:

- Recalculated TB-114 normalization independently from the raw PI, LIMS and lot files for every usable day: matches the workbook within 0.03 °F. The TB-114 worked check also matches (656.6 °F).
- Refitted the aging rates: 1.6 °F/month before the trip, about 4.8 since 1 April, trip step about 8 °F. All match the memo.
- Carrick's 7.2 °F/month is reproduced by one line through the trip. With the trip as a step, the rates are 0.5 and 1.8, as stated.
- Compared all 5,148 PI rows in the workbook with the CSV: no differences. Rejected LIMS results are excluded correctly.
- Silicon balance: 529 lb charged to the end of the last finished lot, and the guard filled about 30 March against about 472 lb capacity. Matches.
- Rebuilt the forecast in Python: Karen's plan goes under 90.0 on 1 July, 88.4 on 4 October and 720 °F on 2 December. The best October saturates at any temperature is 89.8. All match.
- Re-ran the single-change cases for 1,060 bbl/d alone (24 July) and for 1,060 with purge 62 (15 October): both match.
- Hydrogen and cost: 445 Mscf/d at 1,060, 487 at 1,180, \$480/day and \$65,000 to 4 October all check.
- Order dates: 14 weeks back from 16 October, the quote lapse on 3 July and the regeneration slot end on Saturday 17 October are all right.
- Added about eight weeks of synthetic PI, LIMS and lot data and recalculated in LibreOffice: trend, forecast and data checks updated correctly.
- Barrel balance: 14,424 bbl of spot given up, 2,471 bbl surplus and a 7,719 bbl outage gap all check.
- Checked the fallback charge of 1,010 bbl/d against contract volumes: it falls short in July, August and September.
- Viewed all memo pages and the workbook page images: three pages, charts readable, nothing overlapping.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. SHORT ANSWER. Run as planned, the unit does not reach October 5 on specification. It makes October 5 with a modest margin if four things change together: purge back to about 62 Mscf/d, charge held to about 1,056 to 1,085 bbl/d, GEN oil kept out, and temperature no longer raised to hold sulfur at 100. Keep the October 5 date. Do not go down August 31 and do not slip to March 2027.
   - The work **agrees**
2. TERMS. WABT is the weighted average bed temperature. Normalized WABT is the temperature the catalyst would need at fixed reference conditions; as catalyst ages it rises. Saturates is the share of the oil that is fully hydrogenated; below 90.0 wt% the product is not API Group II and cannot be sold as FC-150N.
   - The work **agrees**
3. NORMALIZED WABT (TB-114, thermocouple TI-3022B excluded). Early to mid April 2025: 642 °F. Just before the January 22 trip: 657. After restart: 665. Early May 2026: 675. Slopes: 1.6 °F per month from April 2025 to January 2026; step of about 8 °F; about 1.9 from late January to mid March; about 4.4 from late March to May 12. Monthly averages of raw WABT: 644 in April 2025, 671 in May 2026. The raw rise is smaller than the normalized rise mostly because charge fell from 1,150 to 1,000 bbl/d. TI-3022B drifts low from mid December 2025, reaching about 25 °F low in May. It makes the TY-302 average about 2 °F low.
   - The work **agrees**
4. HYDROGEN. Recycle purity about 84% with 62 Mscf/d purge, 75% with 20. Partial pressure 1,100 and 1,007 psia. Makeup at 1,000 bbl/d is 380 with low purge and about 421 with high purge. Scaling by charge, high purge needs about 448 at 1,070 bbl/d, 455 at about 1,085 to 1,090, and about 488 at 1,180. The contract maximum is 455. History agrees: about 478 at 1,150 bbl/d in 2025, when the maximum was 500.
   - The work **agrees**
5. SATURATES, D2007 BASIS (D7419 result minus 0.9). April to October 2025: about 92.2 to 92.6. After the purge cut: about 92.1. Early May 2026: 91.2. September 2025 trial: 92.2 to 92.8 with +12 °F. April 2026: 91.4 to 91.0 with +12 °F, back to 91.3 after. February 24 to March 6 purge on bypass: 91.4 to 92.2, back to 91.3. Purge cut in November: 92.8 to 92.2.
   - The work **agrees**
6. FORECASTS (D2007 saturates, two independent estimates: the process relation used to build the data, and a fit made only from the supplied files).<br>Plan as written: below 90.0 on June 29 and July 1 respectively; 87.8 to 88.4 by October 5. WABT would be about 705 to 709 °F on October 5, still under 720, which is why a temperature-only view passes it.<br>Plan with GEN removed only: fails in July. Plan with purge restored only: fails between August and mid September, and breaks the hydrogen limit. Rate 1,070 with purge but GEN kept: borderline, from failing in early September to about 90.1 on October 5.<br>All changes, sulfur still held at 100: 90.6 to 91.1 on October 5. All changes with sulfur allowed to rise to about 130 to 160 mg/kg: 91.0 to 91.6, at WABT of about 660 to 680 °F. Above about 200 mg/kg the reactor is too cool and saturates stop improving or fall. A simple regression is an acceptable forecasting method if it captures rate, hydrogen pressure and the loss of activity.<br>Future decline without GEN: roughly 2 to 3 °F per month, because the remaining 2 mg/kg of silicon now passes the spent guard.
   - The work **agrees**
7. SILICON. Lot volume times density times ICP silicon gives about 149 lb by October 2, 2025, 340 by mid January, 435 to 455 by mid March, about 530 by May 12. Nominal capacity is 6,900 lb of guard catalyst times 6.4 to 7.0 lb per 100 lb at 610 to 635 °F, or 440 to 485 lb. Slip normally starts before full saturation. Regression of lot silicon on GEN percentage gives an intercept of 2 and about 47 mg/kg for pure GEN oil.
   - The work **agrees**
8. PRESSURE DROP. R-301 is about 23 psi now, about 27 corrected to 1,100 bbl/d. Extrapolated to October 5 it is about 35 at 1,100 and about 39 at 1,180, under the 50 limit. Not the first limit. Different flow exponents do not change this.
   - The work **agrees**
9. TEMPERATURE AND SULFUR. The specification allows 300 mg/kg. The 100 target is an internal habit from 2019. Sensible targets: WABT held near or a little below today's 671 °F, with a ceiling somewhere from 670 to 685, and sulfur allowed to drift to about 130 to 200 mg/kg. Changes should be made in small steps with daily lab checks.
   - The work **agrees**
10. FEED AND SALES. Without GEN, feed is 1,060 bbl/d in June, 1,085 in July and August, 1,075 in September, so the recommended rate is covered. Firm sales need charge of 1,010, 1,056, 1,056 and 1,036. GEN, up to 130 bbl/d, fits the 150 bbl/d fuel oil outlet.
   - The work **agrees**
11. TURNAROUND. Reload of R-302 starts October 19, catalyst on site by October 16, less 14 weeks gives July 10. The quotation expires July 3. Earlier is better. Bed 1 alone is 4,700 lb, \$84,600; all beds \$391,300. Ordering all three beds fresh, or bed 1 fresh and deciding on beds 2 and 3 from spent samples, are both acceptable. Bed 1 takes most of the silicon because it sees the feed first. Contractors can be confirmed for October 5 before the May 29 free-change date.
   - The work **agrees**
12. WHY NOT AUGUST 31. Under the plan the product fails before then anyway, contract barrels in peak months cannot be covered from tank, and the claimed rate of decline is an artifact. Carrying the August date as a fallback is acceptable.
   - The work **agrees**
13. ACCEPTABLE ALTERNATIVES. A June rate up to the hydrogen ceiling, or a lower June rate down to 1,010. Keeping some GEN only if the forecast shows the margin. A mid-cycle guard change is poor value: it needs at least 9 days down, but mentioning it as a contingency is fine. Asking the lab to run D2007 weekly, and sampling R-301 outlet oil for silicon, are good additions but carry no points.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Saturates, not temperature, end the run. The temperature trend (data export), the sales minimum (specification) and the lab results have to be put together. The vendor and the operations superintendent discuss only the 720 °F limit. A professional forecasts every limit and takes the first one reached.
- Aromatics saturation has become limited by equilibrium. No file says so. The evidence is two identical 12 °F temperature increases, in September 2025 and April 2026, that moved saturates in opposite directions. A professional stops raising temperature to hold sulfur, which has 200 mg/kg of slack against the specification.
- The lab changed method on February 2, 2026. The email gives side-by-side results (D7419 about 0.9 higher), the lab export shows as-measured results, and the specification names D2007. Uncorrected, saturates look flat at about 92; corrected, they are about 91.2 and falling.
- The decline has three causes with different shapes: steady coking, a step from the January 22 hydrogen loss (shift log), and silicon poisoning since March. The silicon part needs the lot log, the bulletin capacity table and the data sheet catalyst weight, plus the knowledge that landfill and digester gas engines contaminate oil with silicon.
- The hydrogen saving in November 2025 lowered recycle purity and saturates. Ten days in February and March 2026 with the purge on bypass show that the loss is reversible. But the hydrogen contract was cut to 455 Mscf/d in January (plan workbook), so a full purge and 1,180 bbl/d cannot both be had, and the contract volume sets a floor. Spot sales have to give.
- The turnaround scope regenerates the main catalyst and lists fresh NV-812 as not required. Silicon poisoning is not reversed by regeneration, and the 14-week lead time in the vendor quotation makes the order urgent.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Says the summer plan as written fails before October 5, on product saturates, with a date. | States that at the planned 1,120 to 1,180 bbl/d with current practice the product falls below the 90.0 wt% saturates minimum before October 5, and that this is the limit that stops the unit first, ahead of the 720 °F temperature limit. Gives a date or window that falls between June 10 and August 15, 2026 (best estimate: about July 1, when the rate steps to 1,180). |
| c2 | 7 | Puts all saturates results on the D2007 basis before trending or comparing with 90.0. | Notices that the lab moved from D2007 to D7419 on February 2, 2026, that D7419 reads about 0.9 wt% higher (range 0.8 to 1.0), and that the sales specification names D2007. Corrects the results and reports current saturates of about 91.2 (accept 91.0 to 91.5), not 92.1. |
| c3 | 12 | Recognizes that raising reactor temperature now lowers saturates, and explains why. | Says more temperature no longer helps saturates and makes them worse, because adding hydrogen to aromatics gives off heat and is reversible, so at high temperature it is limited by equilibrium. Supports it with plant data: the 12 °F increase in September 2025 raised saturates (about +0.4 to +0.6) while the same increase on April 7 to 17, 2026 lowered them (about -0.3 to -0.6), although sulfur fell both times. Concludes that the 720 °F headroom cannot be used, and that operators must stop raising temperature to hold 100 mg/kg sulfur. |
| c4 | 7 | Normalized bed temperature by TB-114 is calculated correctly over the cycle. | Normalized WABT is about 642 °F in early to mid April 2025, about 657 °F just before the January 2026 trip and about 675 °F in early May 2026, each within 1.5 °F. This needs mass-weighted beds, 1/3 inlet and 2/3 outlet, absolute pressure, hydrogen fraction of recycle plus makeup gas, feed sulfur by lot, and thermocouple TI-3022B left out or corrected from December 2025. |
| c5 | 8 | Splits the activity loss into steady decline, a January step and a faster decline since March. | Shows three parts: steady loss of about 1.6 °F per month (accept 1.3 to 2.0) to January 2026; a one-time step of about 8 °F (accept 6 to 10) from the January 22 loss of hydrogen; and a faster rate since about mid or late March of about 4.4 °F per month (accept 3.3 to 5.5). Forecasts from the recent rate, not from one line through all the data. |
| c6 | 7 | Silicon balance shows the guard bed is full, and links this to the faster decline. | Adds up silicon by lot: about 530 lb fed to May 12 (accept 490 to 570) against a guard capacity of roughly 440 to 490 lb at its bed temperature of about 610 to 635 °F. Finds that capacity was reached around March 2026 and that silicon is now passing to the main catalyst, which matches the faster decline. |
| c7 | 7 | Traces the silicon to the GEN stream and takes it out of the charge. | Identifies GEN (landfill and digester gas engine oil, from October 2025) as the source, backed by the lot log: GEN oil holds about 45 to 50 mg/kg silicon against about 2 for the rest, so about 8% of the feed brings roughly 60 to 70% of the silicon. Recommends sending GEN to the recycled fuel oil outlet until the turnaround. Says decline will slow but not fully recover, because silicon already on the catalyst stays and the guard is spent. |
| c8 | 8 | Finds that the November purge cut lowered hydrogen partial pressure and saturates, and that this is recoverable. | Links the November 17, 2025 purge cut (62 to 20 Mscf/d) to recycle purity falling from about 84% to 75% and hydrogen partial pressure from about 1,100 to 1,007 psia (accept within 20). Puts the cost at about 0.6 to 1.0 wt% saturates. Cites February 24 to March 6, 2026, when the purge ran near 62 again and saturates rose about 0.6 to 1.0 then fell back. Recommends restoring the purge to about 60 to 65 Mscf/d now. |
| c9 | 9 | Sets a charge rate that fits both the hydrogen supply limit and the firm contract volume. | Shows that restored purge at 1,180 bbl/d needs about 480 to 495 Mscf/d of makeup, above the 455 contract maximum, so rate and purge cannot both be had. Finds a ceiling near 1,085 bbl/d (accept 1,065 to 1,110) and a floor of about 1,056 bbl/d in July and August for contract sales of 1,030 at 97.5% yield. Recommends a July and August rate of about 1,055 to 1,090 and says spot sales are what is given up. |
| c10 | 8 | Forecasts the recommended operation to October 5, with margin, uncertainty and action triggers. | Gives a calculated forecast for the recommended combination on October 5, D2007 basis, between 90.3 and 91.8 wt% (best estimate about 91.0). Says how sure it is. Gives at least one numeric trigger with an action, such as a D2007 result below 90.5 leading to a rate cut. Operating targets include a numeric temperature ceiling or target and a relaxed sulfur target above 100 but well under the 300 limit. |
| c11 | 7 | Changes the turnaround scope: regeneration will not restore silicon-poisoned catalyst, so fresh NV-812 must be ordered. | Says silicon is a permanent poison that burning off coke does not remove, so regenerating all of R-302 as planned is wrong for at least bed 1. Recommends fresh NV-812 for bed 1 or more (4,700 lb for bed 1). Gives an order deadline worked from the 14-week lead time, between June 26 and July 10, 2026, or an earlier date. Keeps the October 5 start. |
| c12 | 4 | Explains specifically why both the Carrick and the Russell Sullivan forecasts are wrong. | Carrick: its 7.2 °F per month comes from one line across January 5 to February 27, which spans the January 22 step (and it held hydrogen pressure at 1,100 psia). Russell: he used the raw TY-302 average while charge fell from about 1,150 to 1,000 bbl/d, which hid the loss, and quoted uncorrected saturates. Says both looked only at the temperature limit. |
| c13 | 3 | Workbook updates when new days are added. | WABT, hydrogen partial pressure and normalized WABT are live formulas from pasted-in data, with constants in one place. Adding a new day, by the instructions given, extends the calculation and the trend chart. |
| c14 | 3 | Memo is three pages or fewer, opens with the answer, and its charts carry the argument. | The first paragraph gives the answer on October 5 and what to change, in words a non-specialist follows. At least one readable chart shows saturates on the D2007 basis against 90.0 with the forecast, and the January and March changes are visible on a chart. |

Fatal mistakes:

- Recommends running the summer plan at 1,180 bbl/d and raising reactor temperature as needed to hold quality.
- Recommends postponing the turnaround to 2027 or otherwise says the unit can run well past October without changing how it is operated.
- Reports no limit on saturates at all, so that off-specification base oil would be shipped to contract customers.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
