# Review the SunReturn 20 solar specification

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Solar Energy Systems Engineers](../README.md) › demanding assignment for O\*NET task 16564

> **O\*NET task:** Review specifications and recommend engineering or manufacturing changes to achieve solar design objectives.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Review a solar water heating specification for three senior living buildings, and recommend the changes needed to meet its design objectives. |
|:---|:---|
| Employer (invented) | Pogue Run Thermal Products, Inc., Indianapolis, IN |
| To hand over | Word memo of up to four pages and an Excel workbook |
| Time a person needs from scratch | **40 hours** (three estimates: 40, 40, 44) |
| Left for a person after the AI | **1 hour 51 minutes**, so 95.4% of a person's time is saved (three judges: 1 hour 50 minutes, 1 hour 51 minutes, 1 hour 53 minutes) |
| Mistakes that matter | **4**, and 4 harmless slips |
| The AI worked for | 18 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **SR-20 Rev C review: meeting notes and action item**
>
> **Pogue Run Thermal Products, Inc., Indianapolis**  
> **Meeting:** Tuesday, April 14, 2026, 1:30 pm  
> **Present:** Denise Dominguez (VP Engineering), Maxine Kelly (Product), Charles Sanchez (Manufacturing and Purchasing), Hiroshi Boyd (Controls), Edward Thibodeaux (Service), Donald Hill (Applications)  
> **Notes by:** Denise
>
> **Where we are**
>
> - ES-0412 Rev C is the SunReturn 20 spec for the three Larkfield pilot buildings: Fishers, Irvington and Greenwood. Nothing has been ordered yet.
> - Maxine's design objectives are at issue 3. The Irvington survey came in after Rev C was written.
> - Edward wants antifreeze in the loop. Maxine does not. We left it open.
> - Charles has priced the changes people have raised so far. Being on his list doesn't mean it is approved.
> - The Change Board meets Tuesday, April 28. Orders go out the next day.
>
> **Action item: solar systems engineer. Due Thursday, April 23.**
>
> Review Rev C against the design objectives for all three buildings. Tell the Change Board what to change so the pilot meets them. If the objectives can't all be met, say which one gives, what it costs, and why that one.
>
> Hand over two files:
>
> 1. **A memo to the Change Board (Word, four pages at most).** Give your recommendation, the reasons behind the main changes, the cost against the allowance, and a straight answer to Edward. The board will decide from this, and half of them are not engineers.
> 2. **A workbook (Excel).** Include:
>    - A change list. For each spec paragraph you would change, give the paragraph number, the new wording ready to paste into Rev D, and the reason. Include anything that has to change on the P&ID.
>    - The build and settings for each building: collectors, equipment, pipe size, pump speeds, control settings and reservoir fill.
>    - Your calculations, so Hiroshi and I can follow them.
>    - The cost roll-up and ship dates.
>
> If you think something in Rev C should stay as it is even though someone has questioned it, say so. Use the files in the folder. If you have to assume something, write it down and carry on.
>
> Denise

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2026-03-30\_Rodriguez\_NX-380M\_drainback.eml](inputs/2026-03-30_Rodriguez_NX-380M_drainback.eml) · email, 1 KB
- [2026-04-08\_Thibodeaux\_freeze\_failures.eml](inputs/2026-04-08_Thibodeaux_freeze_failures.eml) · email, 1 KB
- [Collector\_data\_sheets.pdf](inputs/Collector_data_sheets.pdf) · PDF, 53 KB
- [ES-0412-F\_fchart\_RevC.xlsx](inputs/ES-0412-F_fchart_RevC.xlsx) · Excel workbook, 22 KB
- [ES-0412\_RevC\_SunReturn20\_spec.docx](inputs/ES-0412_RevC_SunReturn20_spec.docx) · Word document, 40 KB
- [Larkfield\_site\_surveys.pdf](inputs/Larkfield_site_surveys.pdf) · PDF, 129 KB
- [P-0412-01\_RevC\_PID.pdf](inputs/P-0412-01_RevC_PID.pdf) · PDF, 32 KB
- [Pump\_HX\_reservoir\_data.pdf](inputs/Pump_HX_reservoir_data.pdf) · PDF, 97 KB
- [SR20\_change\_prices\_2026-04-10.xlsx](inputs/SR20_change_prices_2026-04-10.xlsx) · Excel workbook, 10 KB
- [SR20\_design\_objectives\_issue3.docx](inputs/SR20_design_objectives_issue3.docx) · Word document, 38 KB
- [TR-0317\_drainback\_test\_report.docx](inputs/TR-0317_drainback_test_report.docx) · Word document, 38 KB
- [TR-0317\_logger\_export.csv](inputs/TR-0317_logger_export.csv) · CSV table, 19 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [SR20\_RevC\_review\_memo.docx](output/SR20_RevC_review_memo.docx) · Word document, 101 KB
- [SR20\_RevC\_review\_workbook.xlsx](output/SR20_RevC_review_workbook.xlsx) · Excel workbook, 134 KB

SR20\_RevC\_review\_memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="SR20_RevC_review_memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="SR20_RevC_review_memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Denise,
>
> The Change Board memo (three pages) and the workbook are ready. My recommendation is not to build Rev C as written.
>
> **What's wrong with Rev C**
> - The NX-380M collector and the check valves hold water on the roof, where it can freeze.
> - The pump settings never fill any of the three arrays. At Irvington the pump cannot lift water to the roof at all.
> - The open vent breaks the flow once the water gets hot.
>
> **What I recommend**
>
> | | Fishers | Irvington | Greenwood |
> |---|---|---|---|
> | Collectors | 20 TS-410H | 18 CR-40S | 20 TS-410H |
> | Solar share (contract 50%) | 51.0% | 52.4% | 51.0% |
> | Truck out / needed | June 10 / June 12 | July 15 / July 24 | June 10 / June 26 |
>
> All three use the same skid, with a sealed reservoir, a larger heat exchanger and a pump with no flow check. Irvington's reservoir goes in room 612.
>
> **Which objective gives:** cost. The changes come to \$14,782, which is \$782 over the allowance. None of the builds I priced met the other objectives for \$14,000.
>
> **Answer to Edward:** no antifreeze. The evidence points to the replacement pumps at Kokomo and Muncie, which were stock EC-46s with a built-in flow check. The labels on those two pumps should be read to confirm it.
>
> **Before Rev D goes out**
> 1. **One freeze gap remains.** If a controller output sticks on, a warm tank protects the roof for about one night at −22 °F. A separate cutout switch fixes this, but Charles hasn't priced it, so it is not in the \$14,782.
> 2. **Fishers has two days to spare.** The reservoir order should go out first on April 29.
> 3. **Rev C's solar figures were about six points too high.** If Larkfield has seen them, they need correcting.
> 4. **Some ratings aren't in the folder.** These are the reservoir under slight vacuum, the collector sensor at 425 °F, and the heat exchanger pressure at Irvington. The workbook says who should check each one.
> 5. **Larkfield must agree to room 612, and the contractor must hear about the pipe change** (1-1/2 inch everywhere) before buying.
>
> My assumptions are listed in the workbook. The glycol temperatures and the elevator-room rule come from general engineering knowledge, not your files. I left the name on the memo's "From" line blank for you to fill in.
>
> Files are in output/:
> - SR20_RevC_review_memo.docx
> - SR20_RevC_review_workbook.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **1 hour 50 minutes**. The diagnosis, equipment choices, solar figures and answer to Edward are sound and usable. But the Board would approve an incomplete cost and an unspecified freeze safeguard, with an overstated assurance about how long the roof is protected.
  - Specify the separate 40 °F cutout switch: write its paragraph, add it to the drawing, get a price and lead time, and update the cost total the Board approves. (60 minutes)
  - Correct the claim that a warm tank protects the roof for one night; the calculation shows only 8 to 13 hours at Fishers and Greenwood. Fix memo, message and workbook. (15 minutes)
  - Get a price for the steel bearing plate under Irvington's reservoir, or state clearly who supplies it, and carry that into the cost table and memo. (20 minutes)
  - Correct new paragraph 5.3, which labels the height alone as the full filling head; insert the figures with pipe friction, about 39, 31 and 36 ft. (10 minutes)
  - Add paragraph 1.1 to the change list so the new specification stops saying every building has 20 collectors, since Irvington now gets 18. (5 minutes)
- **1 hour 51 minutes** (counts). The main design choices, costs and answer on antifreeze are sound and well supported. But the Board would approve an incomplete cost and an unfinished freeze safeguard, and a few paste-ready specification paragraphs are wrong.
  - Add the separate 40 °F pump cutout switch to the specification and drawing, get a price, and update the total the Board is asked to approve. (50 minutes)
  - Correct the memo's claim that a warm tank protects the roof for one night; at two buildings it may last only 8 to 13 hours. (10 minutes)
  - Price the steel plate required under Irvington's reservoir and add it to the cost, or tell the Board plainly it is not included. (15 minutes)
  - Correct the statement that tank pressure stays under 15 psi, and tell the Board the relief valve may lift in hot sun. (15 minutes)
  - Change the pump setting instruction so flow stays at 20 gallons a minute with a cold tank, in both the specification and settings sheet. (10 minutes)
  - Correct the pump filling figures in new paragraph 5.3, which give only the height and leave out pipe friction. (7 minutes)
  - Add paragraph 1.1 to the change list, so the specification no longer says every building has 20 collectors when Irvington gets 18. (4 minutes)
- **1 hour 53 minutes**. The main recommendations, calculations and answer on antifreeze are sound and well supported. But the Board would approve an incomplete cost and an unfinished freeze safeguard, and a few specification lines would mislead whoever builds from them.
  - Write the missing specification paragraph and drawing change for the separate 40 °F pump cutout switch, get a price, and add it to the cost total and the Board's approval request. (50 minutes)
  - Get a price for the steel plate required under Irvington's reservoir, or confirm the kit includes it, and correct the cost table and overrun. (15 minutes)
  - Correct the claim that a warm tank protects the roof for one night; the calculations show only about 8 to 13 hours at Fishers and Greenwood. (10 minutes)
  - Change the pump-setting instruction so a loop adjusted while warm still delivers the required 20 gallons a minute when the tank is cold. (10 minutes)
  - Correct the statement that reservoir pressure stays under 15 psi, and tell the Board the relief valve may open briefly in hot sun. (15 minutes)
  - Add paragraph 1.1 to the change list so the new specification no longer says every building has 20 collectors. (5 minutes)
  - Correct new paragraph 5.3, which labels the height the water is lifted as the full pumping load during filling. (8 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The freeze objective is met only if a separate 40 °F cutout switch is added. The work gives no specification paragraph, drawing change or price for it, so the package the Board is asked to approve still fails that objective. *(missing)*
2. The Board is told a warm tank protects the roof for one night at −22 °F if a control sticks on. The workbook shows only 8 to 13 hours at Fishers and Greenwood, shorter than a January night, so pipes could freeze the first night. *(reasoning or advice)*
3. The workbook says sealed reservoir pressure stays under 15 psi at the 180 °F limit. Its own calculation shows 15.1 to 15.3 psi once the array drains in full sun, so the relief valve may lift and lose air. The memo never says so. *(fact or figure)*
4. The new specification requires a steel bearing plate under Irvington's reservoir, but the priced kit does not include one. It is missing from the \$14,782 and not flagged, so the Board is approving an incomplete cost. *(missing)*

Slips that would do no harm:

1. Paragraph 1.1 of the specification still says each system has 20 collectors, because the change list omits it. Irvington now gets 18, so the new revision would contradict itself. *(missing)*
2. New paragraph 5.3 gives 32, 15 and 23 ft beside 'filling head, including lift'. Those are the lift alone. With pipe friction the filling head is about 39, 31 and 36 ft. *(wording)*
3. Installers are told to set the pump to 20 to 21 gallons a minute with the loop warm. Cold water drags more, so a loop set at 20 hot would run at about 19 on a cold tank, just under the required 20. *(reasoning or advice)*
4. The controls sheet gives about 15 to 17 °F as the highest normal collector-to-tank difference. That is the hot-tank case. With a cold tank it is about 24 to 27 °F, still below the 35 °F trip setting. *(fact or figure)*

The verdict: The equipment choices, solar shares, costs and ship dates are sound, and the antifreeze question gets a clear, well-argued answer. However, the freeze-protection switch it depends on is not specified or priced, and the remaining freeze risk is understated to the Board.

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
| What it does best | It finds the real causes of freezing, failed filling and overstated solar output, then turns them into a priced, site-by-site fix with paste-ready wording. | It finds the real causes of freezing in the test log and pump codes, and turns them into a costed design with paste-ready specification wording. | It finds the real causes of failure, including trapped water, pump flow checks and overstated solar figures, and turns them into a costed, building-by-building fix. |
| What holds it back | The stuck-control freeze gap is left without specification wording or a price, and the memo overstates how long a warm tank protects the roof. | The stuck-control freeze gap is left without a written paragraph or price, and the one-night protection claim is too optimistic for two buildings. | The last freeze gap is left without specification wording or a price, and the memo overstates how long a warm tank protects the roof. |
| Why this grade | It catches hidden faults many engineers would miss, answers Edward with evidence and gives the Board a clear decision. The unfinished cutout switch, optimistic one-night claim and unpriced bearing plate need fixing, but the recommendation stands. | It catches nearly every hidden fault, answers Edward with evidence, and gives the Board a clear, costed decision. The freeze cutout and pressure margin need follow-up, but the cutout gap is openly flagged. Most engineers would miss more. | It catches hidden faults many engineers would miss, gives a clear decision, and supplies paste-ready wording, settings and costs. The unfinished freeze cutout and small cost omission need follow-up, but the cutout is openly flagged. |

<details>
<summary>1 report that did not hold when checked</summary>

- 'Keep Greenwood below 89% (DO-3)' is slightly too high. The limit is about 88%.
  - Dropped: The limit works out at about 88.2%. 'Below 89%' means 88% in whole steps, which passes. This is rounding, not an error.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Re-coded the f-chart from the ES-0412-F inputs: 51.0 / 52.4 / 51.0% and 48,960 / 52,265 / 48,905 kWh all match. Option rows (DW-20, DW-30, 21 collectors, 16 CR-40S) also match.
- Cost roll-up rebuilt from the price list: \$14,782 total, \$782 over. Memo savings (\$1,635, \$1,080), hold-backs (\$7,140, \$13,820), antifreeze \$7,530 and the \$14,656 option are all correct.
- Ship dates from 29 April plus lead times plus one week: 10 June, 15 July and 10 June are correct.
- TR-0317 logger re-read: about 3.0 gal held in the collectors and 4.4 gal behind CV-1. Both match the tube and supply pipe volumes.
- Head, pump speed, pump share (1.23 / 1.15 / 1.39%), fill volumes (59 / 44 / 71 gal) and room 612 floor load (94 lb/ft2) check out.
- Change list compared paragraph by paragraph with ES-0412 Rev C: paragraph 1.1 was missed, and the 40 °F cutout has no wording.
- Stuck-on freeze case recalculated: 12.7 h from a 120 °F tank, 7.9 h from 80 °F and about 5.8 h from 66 °F at Fishers and Greenwood. The 'one night' claim does not hold.
- Sealed reservoir pressures traced: the stagnation row gives 15.06 / 15.26 / 15.16 psig, above the 15 psig limit.
- Memo is three pages, inside the four-page limit. Memo pages and workbook layout are readable.

Inspector 2:

- Rebuilt the f-chart in Python: 51.0 / 52.4 / 51.0% for the Rev D build matches. DW-20, DW-30 and the 49.3% for TS-410H at Irvington match too.
- Added up the cost roll-up from the price list: \$14,782 total, \$782 over. Alternatives B to F also check, and I found no cheaper build that meets the other seven objectives.
- Ship dates from April 29 plus lead times plus one week: June 10, July 15 and June 10, with 2, 9 and 16 days in hand. All correct.
- Reservoir volumes, fill levels (59 / 44 / 71 gal), the 103 gal 2 in pipe check at Greenwood and the 94 lb/ft2 floor load: all correct.
- Head, speed and pump electricity against the EC-46 table: the set speeds and the 1.23 / 1.15 / 1.39% shares hold. The trim instruction does not.
- TR-0317 logger: 3.0 gal retained in the collectors and 4.4 gal behind the check valve confirmed. The level recovers about 5 minutes after a stop.
- Edward's email, the pump order codes and the glycol cost of \$7,530: facts and figures are right.
- Checked the change list against every paragraph of ES-0412 Rev C: 1.1 is missed, and the cutout has no Rev D wording.
- Compared the stuck-output freeze claim with the Controls sheet: the sheet does not support it.
- Compared the sealed reservoir pressure statements across sheets: they contradict each other.
- Looked at all three memo pages: legible, within the four-page limit, and the chart matches the text.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. TERMS. Drainback: when the pump stops, water falls out of the roof collectors into an indoor reservoir, so nothing outside can freeze. Siphon: once the return pipe is full, the falling water pulls up the rising water, so the pump only has to overcome friction. Lift: height from the running water level in the reservoir to the top of the array. Solar fraction: share of yearly hot water energy that comes from the sun.
   - The work **agrees**
2. REFERENCE BUILD, ALL SITES. Skid: EC-46-NC pump, DW-50 exchanger, RS-100S sealed reservoir, no CV-1, 15 psig relief valve on the reservoir. Roof: no AV-1, brass unions, high-temperature (mineral fiber) insulation near the collectors. 1-1/2 in type L supply and return. Water only, no expansion tank, double-wall exchanger (these stay as in Rev C). The cast iron pump is fine once the loop is sealed, so stainless is not needed. Pitch raised from 1/8 to 1/4 in per ft is common good practice; credit it under c14 at most.
   - The work **agrees**
3. BY SITE.<br>Fishers: 20 TS-410H, 4 banks of 5. Solar fraction 51.0%. Lift 32 ft. Drained volume 40.8 gal. Reservoir fill about 59 gal or more. Run speed 76%. Pump electricity 1.1%.<br>Greenwood: 20 TS-410H, 4 banks of 5. Solar fraction 51.0%. Lift 23 ft. Drained volume 52.5 gal. Fill about 71 gal or more. Run speed 85%. Pump electricity 1.4%.<br>Irvington: 18 CR-40S, 3 banks of 6, reservoir in room 612. Solar fraction 52.4%. Lift 15 ft. Drained volume 25.4 gal. Fill about 44 to 65 gal. Run speed 77%. Pump electricity 1.1%. The 125 lb per sq ft floor limit caps the fill at about 65 gal on a 30 x 30 in stand.<br>Fill limit in the RS-100S is 88 gal at all sites. Fill = 18 gal running minimum + drained volume.
   - The work **agrees**
4. SOLAR FRACTIONS FROM THE WORKSHEET (Fishers / Irvington / Greenwood).<br>Rev C as filed: 60.5 / 58.5 / 60.5. Rev C corrected: 53.7 / 51.8 / 53.6.<br>Correction: FR(ta) = 0.795 x 3.432/3.772 x 0.978 = 0.707. FR UL = (3.65 + 0.0145 x 40) x 0.910 x 0.978 = 3.76 W/m2-K.<br>TS-410H, 20: DW-20 49.0 / 47.2 / 48.9. DW-30 49.7 / 48.0 / 49.7. DW-50 51.0 / 49.3 / 51.0.<br>TS-410H, 24: DW-20 53.9 / no room / 53.9.<br>CR-40S with DW-50 at Irvington: 16 gives 48.3, 18 gives 52.4, 20 gives 56.1.<br>Worksheet entries: TS-410H 0.712 and 4.90 W/m2-K, area 3.755. CR-40S 0.742 and 3.75 W/m2-K, area 3.760. (Btu/h-ft2-F x 5.678.) Correcting for flow lower than the test flow takes off about 0.2 points and changes nothing.
   - The work **agrees**
5. SIPHON. Air pressure at about 820 ft is 14.28 psia. Vapor pressure is 0.36 psi at 70 F, 2.89 at 140, 4.74 at 160 and 7.51 at 180. Limit = (pressure - vapor pressure) / water weight per ft. Vented: 32 ft at 70 F, 27 at 140, 22 at 160, 16 at 180. Return friction at 20 gpm adds about 1 ft (2 in pipe) or 5 ft (1-1/2 in) at Fishers. Sealed at 0 psig cold: 32 ft at 70 F, 37 at 140, 40 at 180. Irvington from the ground floor (64 ft) fails either way. Greenwood (23 ft) is marginal if vented and hot.
   - The work **agrees**
6. RESERVOIR PRESSURE AT 180 F. Cold charge 0 psig gives 10 to 12 psig. 2 psig gives 13 to 14. 5 psig gives 17 to 18. 10 psig gives 23 to 25. The relief valve opens at 15. The RS-120P (50 psig) is ruled out by its 14 week lead, which makes Irvington about 3 weeks late.
   - The work **differs, and the work is right**: Work gets about 14 psig because it uses 195 °F water returning from the array, not 180 °F.
7. PUMP. EC-46 head = 46 x speed squared - 0.0275 x gpm squared. Friction at 20 gpm, 1-1/2 in pipe, DW-50: Fishers 16 ft, Greenwood 22 ft, Irvington 17 ft. Filling flow at the top of the array: 1-1/2 in pipe with DW-50 gives 16, 19 and 23 gpm. Rev C (2 in, DW-20, NX-380M) gives about 14 gpm (1.4 ft/s) at Fishers and 18 gpm (1.9 ft/s) at Greenwood. 2 ft/s in 2 in pipe needs 19.3 gpm. Pipe holds 0.161 gal/ft (2 in) or 0.0924 gal/ft (1-1/2 in). Full speed all the time uses about 1.8 to 2.0%, over the 1.5% limit. HM-98 at Irvington with the reservoir downstairs uses about 4%. Even with some siphon it uses about 2%.
   - The work **agrees**
8. CONTROL DIFFERENCE. A standard test (Duffie and Beckman) says stop difference / start difference should be no more than about 0.1 here. Rev C is 0.5. A common good setting is start 20 F, stop 3 F, minimum run 5 min.
   - The work **agrees**
9. COST. Collectors: Fishers 20 x \$79 = 1,580. Greenwood 1,580. Irvington 18 x \$1,004 - 20 x \$742 = 3,232. DW-50 3 x 595 = 1,785. RS-100S 3 x 735 = 2,205. EC-46-NC 3 x -18 = -54. CV-1 3 x -61 = -183. AV-1 3 x -44 = -132. Unions 58 x 8.50 = 493. Relief valves 3 x 12 = 36. Firmware 900. Remote kit 1,240 + 2,100 = 3,340. Total \$14,782. Optional gauge glass guards add \$108.<br>With 20 CR-40S at Irvington: \$16,807. With 20 TS-410H at Irvington: \$13,147, but 49.3%.<br>With 24 TS-410H and DW-20 at Fishers and Greenwood and 18 CR-40S at Irvington: \$19,633.
   - The work **agrees**
10. SHIP DATES. Orders 29 April. RS-100S 5 weeks + 1 = 10 June, in time for Fishers on 12 June. CR-40S 10 weeks + 1 = 15 July, in time for Irvington on 24 July, but about 5 weeks late for Fishers (\$9,250) and 3 weeks late for Greenwood (\$5,550).
   - The work **agrees**
11. ACCEPTABLE ALTERNATIVES. Holding the order within \$14,000 is acceptable only if the memo says outright that Irvington misses 50% and puts the \$7,140 loss beside it; give half of c13. 2 in pipe at Irvington alone works. Pipe friction methods differ, so accept heads within 20%.
   - The work **does not give this**: Work goes over the allowance openly, so the alternatives were not needed.

</details>

<details>
<summary>Complications built into the files</summary>

- False pass in the drain test (test report, logger file, NX-380M data sheet). The collectors keep about 3 gal. The tech topped up the rig after run 4, so runs 5 and 6 look perfect. A professional compares running levels between runs, measures the shortfall against what the collectors hold, and rejects the collector.
- Siphon limit (spec 5.3, site surveys, knowledge of vapor pressure). Rev C assumes falling return water always balances the lift. In a vented loop with hot water this fails above about 16 to 21 ft, so it fails at Fishers (32 ft). Sealing the reservoir fixes it. The usual advice to add 10 to 15 psig would overload this 15 psig tank once it heats up.
- Irvington lift (survey, pump curves, objectives, knowledge of elevator codes). The obvious answers are a bigger pump or the roomy elevator machine room. Both are wrong. Room 612 works, but the relief valve must then move upstairs with the reservoir.
- Pipe size (spec 8.1, survey lengths, reservoir data, pump curve). 2 in pipe looks safe for the pump. It stops the siphon forming, and it holds more water than the new reservoir can take at Greenwood.
- Collector ratings on different bases (worksheet, data sheets). European ratings use aperture area and mean temperature. The worksheet needs gross area and inlet temperature. Once the NX-380M is dropped, TS-410H passes only with the DW-50 exchanger, and not at Irvington.
- Cost against solar fraction (price list, objectives, worksheet). No build that meets the other objectives fits \$14,000. The cheapest uses 18 CR-40S at Irvington and runs \$782 over, which is far less than the \$7,140 at risk.
- Field failures blamed on water (Edward's email, pump order codes, price list note on C-09). Both failed units had stock replacement pumps with a built-in flow check. The fault is the spare part, not the fluid.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Rejects the NX-380M collector because the test data show it does not drain. | Says the NX-380M must not be used with water, and proves it from the test. In run 4, with the check valve flap out, 58.0 gal went in and only about 55.0 came back. The missing 3 gal (2.8 to 3.2) is about 65% of the 4.6 gal the eight collectors hold, and matches their absorber tubes (8 x 1.40 L = 3.0 gal). Also says the 100% results in runs 5 and 6 are false. The tech had topped the rig up by 3 gal, so the trapped water was still there. The running level of about 47 gal in runs 5 and 6, against 44 in run 4, shows this. |
| c2 | 7 | Removes both check valves and the roof air vent, with reasons. | All three changes are made: (1) delete CV-1; (2) order pump EC-46-NC, because the stock EC-46 in paragraph 5.1 has a second flow check inside it; (3) delete air vent AV-1. Reason for 1 and 2: a check valve holds water in the supply pipe, which then freezes. Reason for 3: the vent lets air into the top of the loop and breaks the siphon, can freeze, or loses the reservoir air. |
| c3 | 6 | Shows that the Rev C solar fractions are overstated, and why. | Says the 60.5%, 58.5% and 60.5% in Appendix A are too high because NX-380M test figures were entered on the wrong basis. They are per aperture area (3.432 m2), and were used with gross area (3.772 m2). They also use mean fluid temperature, while the worksheet needs inlet temperature. Corrected Rev C results are about 54%, 52% and 54% (accept 51 to 57%). |
| c4 | 9 | Picks collectors and heat exchanger that reach 50% solar at every building, with correct figures. | Heat exchanger DW-50 on all three skids. Fishers and Greenwood: 20 TS-410H each, about 51% (accept 50.3 to 51.5%). Irvington: CR-40S collectors, about 52% with 18 or about 56% with 20. Shows that 20 TS-410H at Irvington reaches only about 49%, and that DW-20 or DW-30 leaves Fishers and Greenwood just under 50% (about 49.0% and 49.7%). Any other build that reaches 50% at every site, drains and ships on time, such as 24 TS-410H at Fishers and Greenwood, earns full points if its figures are right. |
| c5 | 5 | Finds that 18 CR-40S collectors are enough at Irvington. | Specifies 18 CR-40S at Irvington in equal banks of 6 (3 banks), giving about 52%. Shows that this is cheaper than 20, saving about \$2,000, and that 16 is too few at about 48%. |
| c6 | 10 | Shows that the vented reservoir cannot hold the siphon at Fishers when hot, and seals it. | Explains that water can only be held up by air pressure less its own vapor pressure. Open to the air at 180 F, the limit is about 16 ft of height, plus up to about 5 ft for return pipe friction (about 22 ft at 160 F). Fishers has 32 ft of lift, so paragraph 5.3 is wrong and flow collapses at the low speed. Changes the reservoir to the sealed RS-100S, and shows that the limit becomes about 32 ft cold and 40 ft hot, before friction. Accept results within 4 ft. |
| c7 | 8 | Keeps the sealed reservoir under its 15 psig limit and puts the relief valve in the right place. | Three things: (1) changes PRV-1 from 30 to 15 psig, because the RS-100S is rated for 15. (2) Seals the reservoir cold at 0 to about 2 psig, and shows why more is unsafe: air sealed at 0 psig reaches about 10 to 12 psig at 180 F, and a 5 psig cold charge reaches about 17 psig. (3) Puts the Irvington relief valve on the reservoir upstairs. At the skid, about 49 ft of water adds 21 psi and would hold a 15 psig valve open. |
| c8 | 10 | Solves Irvington by moving the reservoir to room 612, and rejects the other options with reasons. | Moves the reservoir to room 612, cutting the lift from 64 ft to about 15 ft, so the standard pump works (it makes only 46 ft at no flow). Rejects elevator room EMR-1 because elevator codes (ASME A17.1) allow only elevator equipment there. Rejects stair head ST-2 because it is unheated. Rejects the HM-98 pump on at least one sound ground: about 4% pump electricity against the 1.5% limit, the \$6,800 relisting, a second skid, or three-phase power missing at two sites. |
| c9 | 7 | Changes field pipe from 2 in to 1-1/2 in for the right reasons. | Changes paragraph 8.1 to 1-1/2 in, at least at Fishers and Greenwood, and gives both reasons with figures. (1) Siphon: the return needs about 2 ft/s to carry air down. The pump fills at only about 14 to 19 gpm, under 2 ft/s in 2 in pipe and about 2.5 to 3.5 ft/s in 1-1/2 in. (2) Volume: with TS-410H, Greenwood drains about 73 gal with 2 in pipe, more than the 70 gal of room in the RS-100S. With 1-1/2 in it drains about 52 to 53 gal. |
| c10 | 7 | Replaces the 45% speed and 90 second fill time with worked settings for each building. | Shows that 45% speed gives only about 10 to 13 gpm, not 20. With 1-1/2 in pipe and DW-50, sets about 76% at Fishers, 85% at Greenwood and 77% at Irvington (accept plus or minus 8 points, or values that match the worker's own pipe and exchanger). Shows that filling takes about 2.5 min at Fishers and Greenwood, and sets the high-speed time to 4 to 10 min. Shows pump electricity at or under 1.5% at each site (about 1.1%, 1.4% and 1.1%). |
| c11 | 5 | Protects the system from very hot, empty collectors and from rapid on-off cycling. | Both parts. Heat: adds a lockout so the pump cannot refill collectors above about 200 F (accept 180 to 230 F), and replaces the EPDM couplings and the foam insulation near the collectors, because they are rated 250 F and 220 F against 362 to 401 F dry. Cycling: says start at 10 F and stop at 5 F is too close, and sets start at 18 F or more and stop at 4 F or less, or adds a minimum run time of about 5 min or more. |
| c12 | 5 | Answers Edward: no antifreeze, and names the real cause of the two freeze failures. | Says plainly not to add glycol. Links the Kokomo and Muncie failures to their replacement pumps: stock EC-46 pumps have a built-in flow check, which kept the supply pipe full. The original pumps were the -NC type. Gives at least one sound reason against glycol here: it breaks down in hot, dry collectors, needs yearly checks, or cuts heat transfer. Proposes checking or labeling spare pumps so the fault does not return. |
| c13 | 6 | Gives a correct cost total and argues clearly which objective gives way. | The total matches the recommended build. For the reference build it is \$14,782 (accept \$14,600 to \$15,000), about \$780 over the \$14,000 allowance. With 20 CR-40S at Irvington it is \$16,807. Asks the board to approve the overrun, and compares it with the choice that stays in budget: TS-410H at Irvington costs about \$13,150 but misses 50% and forfeits \$7,140. Confirms that all three ship dates hold. |
| c14 | 5 | The memo lets a non-engineer decide, and the change list can be pasted into Rev D. | The memo opens with the decision needed, its cost and what gives way, explains technical points in plain words, and is four pages or less. The change list gives finished wording with part numbers and values, not advice such as 'review pump'. It covers at least paragraphs 3.1, 3.5, 4.1, 5.1, 5.2, 5.4, 6.1, 7.2 to 7.4, 8.1 and 9.1, and the P&ID. Memo and workbook agree. |

Fatal mistakes:

- Keeps the NX-380M collector on a plain water loop.
- Keeps check valve CV-1 in the collector loop, so the supply pipe stays full of water and freezes.
- Leaves Irvington with a system that cannot lift water to the roof, such as the EC-46 pump with the reservoir in the ground floor mechanical room.
- Charges the 15 psig reservoir to 10 psig or more, or fits it with a 30 psig relief valve.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
