# Forecast 2027 inbound slab logistics cost

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Logistics Engineers](../README.md) › demanding assignment for O\*NET task 15872

> **O\*NET task:** Develop or maintain cost estimates, forecasts, or cost models.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build a 2027 cost model and finance memo for moving imported steel slab from ships at Mobile to the mill dock, and choose the barge fleet. |
|:---|:---|
| Employer (invented) | Harwell Steel Corporation, Tensaw Works, Mobile, AL |
| To hand over | Excel cost model and two-page Word memo |
| Time a person needs from scratch | **65 hours** (three estimates: 55, 65, 75) |
| Left for a person after the AI | **2 hours 45 minutes**, so 95.8% of a person's time is saved (three judges: 2 hours 40 minutes, 2 hours 45 minutes, 2 hours 45 minutes) |
| Mistakes that matter | **6**, and 2 harmless slips |
| The AI worked for | 57 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **To:** whoever has my desk from Monday  
> **From:** Olivia Begay, Inbound Logistics Engineering, Harwell Steel Corporation, Tensaw Works, Mobile  
> **Date:** Friday, December 11, 2026  
> **Re:** 2027 inbound slab cost forecast
>
> I start at the Ohio plant on Monday and this is not done. It is yours now. I will not be reachable, so everything I had is in the folder.
>
> Julia Wallace in Operations Finance needs the 2027 cost forecast for inbound slab, from vessel arrival at Middle Bay to slab on our dock. Her email says how she wants it built. Follow it. She closes her book on Friday the 18th.
>
> Two things to hand over:
>
> 1. **The cost model, one Excel workbook (.xlsx).**
>    - Calendar 2027, by month and by account line, in dollars and dollars per short ton, with the year's reserve shown separately.
>    - Lucas Ruiz will run this all year. He must be able to change tonnage, diesel, contract rates and the number of barges and see the total move correctly. If any part was worked out somewhere other than Excel, put its results in the workbook and tell him when they stop being good and what to do then.
>    - No macros. Finance's machines block them.
>    - A backcast of January to November 2026 against the ledger, line by line, with the differences explained.
>    - Every rate, quantity and assumption traceable to its source file.
>
> 2. **A memo to Julia, copy Lucas, Word (.docx), two pages at most.**
>    - The forecast, the reserve, and what moves the cost per ton from 2026 to 2027, with a dollar amount on each piece.
>    - What could push the year well off the forecast, and by how much.
>    - She will use it to brief Alan Roberts. Neither of them is a logistics person, so write it for them.
>
> One decision goes with it. The barge nomination for 2027 is due to Gulf Tensaw by 5:00 p.m. on December 31. Tell Lucas in the memo how many barges to nominate and what the alternatives would cost. The forecast must be built on the same number.
>
> I did last year's budget the quick way, and the sheet is in the GL file. Keep its account lines so Julia can compare. You are not bound to anything else in it.
>
> I have started nothing you need to undo. Give one forecast, not a menu of them, and be ready to stand behind it. Check your arithmetic before it leaves your hands. Julia will.
>
> Olivia

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2026-12-08\_Wallace\_2027\_plan\_inbound\_slab.eml](inputs/2026-12-08_Wallace_2027_plan_inbound_slab.eml) · email, 2 KB
- [2026-12-10\_Allen\_River\_and\_dock\_notes.eml](inputs/2026-12-10_Allen_River_and_dock_notes.eml) · email, 2 KB
- [Barge\_Towing\_Agreement\_HS-MTA-2209.pdf](inputs/Barge_Towing_Agreement_HS-MTA-2209.pdf) · PDF, 8 KB
- [Barge\_Trip\_Log\_2025-2026.csv](inputs/Barge_Trip_Log_2025-2026.csv) · CSV table, 420 KB
- [GL\_Inbound\_Slab\_2025-2026.xlsx](inputs/GL_Inbound_Slab_2025-2026.xlsx) · Excel workbook, 26 KB
- [Planning\_Assumptions\_2027.xlsx](inputs/Planning_Assumptions_2027.xlsx) · Excel workbook, 7 KB
- [River\_Gauge\_TW1\_Daily\_2016-2026.csv](inputs/River_Gauge_TW1_Daily_2016-2026.csv) · CSV table, 63 KB
- [Slab\_Charter\_Recaps.docx](inputs/Slab_Charter_Recaps.docx) · Word document, 37 KB
- [Slab\_Vessel\_Program\_2027\_rev4.xlsx](inputs/Slab_Vessel_Program_2027_rev4.xlsx) · Excel workbook, 10 KB
- [Stevedoring\_Agreement\_TS-0417.pdf](inputs/Stevedoring_Agreement_TS-0417.pdf) · PDF, 5 KB
- [Terminal\_Daily\_Log\_2025-2026.csv](inputs/Terminal_Daily_Log_2025-2026.csv) · CSV table, 27 KB
- [Vessel\_Log\_2025-2026.xlsx](inputs/Vessel_Log_2025-2026.xlsx) · Excel workbook, 16 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Inbound\_Slab\_Cost\_Model\_2027.xlsx](output/Inbound_Slab_Cost_Model_2027.xlsx) · Excel workbook, 196 KB
- [Memo\_2027\_Inbound\_Slab\_Forecast.docx](output/Memo_2027_Inbound_Slab_Forecast.docx) · Word document, 40 KB
- [slab\_simulation.py](output/slab_simulation.py) · Python code, 26 KB

Memo\_2027\_Inbound\_Slab\_Forecast.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Memo_2027_Inbound_Slab_Forecast.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Memo_2027_Inbound_Slab_Forecast.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> The cost model and the memo to Julia are done. The memo runs two pages, copies Lucas, and is dated December 12.
>
> **The answer**
> - **Forecast:** \$47.46 million, or \$13.69 per short ton on 3.47 million short tons.
> - **Reserve:** \$1.28 million, shown separately.
> - **Against the \$12.84 Julia is carrying:** the forecast is \$0.85 a ton higher, or \$2.96 million. Her rate would be about right only if the mild 2026 river repeated and the dock kept its full depth.
> - **Main causes:** an average winter on the river, and 62 ships queuing for a berth that handled about 45 this year.
> - **Barges:** nominate 30. The expected cost of 24 is \$0.34 million more, and 36 is \$0.18 million more. Notice is due at Gulf Tensaw by 5:00 p.m. on December 31, and sending nothing gets us 24.
>
> **Checks**
> - **Backcast:** contract rates on the logged quantities match the January–November ledger to within \$4,000 on \$29.2 million. That is after setting aside the \$187,500 insurance credit and the timing of demurrage settlements.
> - **Demurrage:** all 70 settlements marked "agreed in full" reproduce to the cent.
> - **Tonnage changes:** I compared the workbook with fresh simulations of the same change. It came within 0.2% of the forecast in most cases. It was off by 0.5% to 0.9% for a few multi-ship changes, such as two extra ships in March.
>
> **What to know before it goes out**
> - **Least certain line:** demurrage, at \$3.06 million. The berth has never been this busy, so the logs offer no precedent.
> - **Reserve limit:** it will not cover a bad river year. A winter like 2020 adds \$7.0 million.
> - **Work done outside Excel:** demurrage, extra barge-days, high-water effects and the reserve come from a simulation. The results are pasted into the workbook, and its Read me sheet says when they expire and what to do then. I added the script as a third file so someone with Python can rerun it.
> - **Assumption to confirm with Randy Lynch:** the 9-foot dock limit costs about 106 tons a barge. I calculated that from the barge dimensions; there is no load test in the folder.
> - **Question for Gulf Tensaw:** the signed 2026 tow rate is \$11,790, but the contract formula gives \$11,765. I used the signed rate. The difference is about \$12,000 in 2027.
>
> Files are in output/:
> - Inbound_Slab_Cost_Model_2027.xlsx
> - Memo_2027_Inbound_Slab_Forecast.docx
> - slab_simulation.py

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **2 hours 40 minutes**. The forecast, reserve and 30-barge advice are sound and well supported. But the workbook must run all year, and its monthly updating steps give wrong totals without warning. Two memo statements would also mislead Finance.
  - Fix the workbook so moving a ship to another month, as the Read me invites, no longer adds \$0.3–0.4 million of false cost; test it on several ships. (45 minutes)
  - Correct the Tracking sheet so entering one account's actual cost leaves the month's other accounts at forecast instead of turning them to zero. (10 minutes)
  - Make tons missed in a closed month carry into later months, or add a clear step for doing so, so a late ship does not cut the yearly forecast. (30 minutes)
  - State in the memo that the \$0.9 million berth closure is an average, and that March or April would cost \$2.1 or \$1.4 million, more than the reserve. (10 minutes)
  - Correct the memo's 38,000 tons said to be unloaded in January 2028 to about 68,800, and explain the offset from December 2026 ships. (10 minutes)
  - Give the simulation script a way to use the actual 2027 river, and write the 1 May update steps to match. (45 minutes)
  - Correct the Read me so a revised ship program is also entered on the Ships sheet, because pasting new simulation results alone leaves added ships out. (10 minutes)
- **2 hours 45 minutes** (counts). The forecast, reserve and 30-barge recommendation are sound and can go to Finance. But the workbook must run all year, and its routine monthly updates, ship re-timing and May refresh would give Lucas wrong totals without warning.
  - Fix the Tracking sheet so an account with no actual cost typed yet keeps its own forecast instead of dropping to zero for that month. (10 minutes)
  - Correct how the workbook handles a ship moving to another month, which now adds \$0.3-0.4 million of false cost, then test it and reword the instruction. (45 minutes)
  - Make tons that slip out of a closed month carry into the next month, so a late ship does not wrongly cut the year's forecast. (30 minutes)
  - Let the simulation script use the actual 2027 river readings, so the promised 1 May update reflects the winter that happened, and test it. (60 minutes)
  - Say in the memo that \$0.9 million for a seven-day berth closure is an average, and that March or April would cost \$1.4-2.1 million, above the reserve. (10 minutes)
  - Correct the Read me: after a revised ship program is simulated, the Ships list and its monthly shares must also be updated. (10 minutes)
- **2 hours 45 minutes**. The forecast, reserve and barge advice are sound and well explained. But Lucas must run the workbook all year, and several of its own update instructions would give him wrong totals without warning.
  - Fix the Tracking sheet so typing one account's actual cost no longer turns that month's other unfilled accounts into zero; each should keep its own forecast. (15 minutes)
  - Correct how the workbook handles a ship changing month, or rewrite that instruction, because following it now adds \$0.3 to \$0.4 million of false cost. (45 minutes)
  - Let the simulation script use the actual 2027 river readings, test it, and correct the instructions for the 1 May re-run. (60 minutes)
  - Make tons that slip out of a closed month carry into the next, or tell Lucas plainly how to enter them, so the forecast is not wrongly cut. (25 minutes)
  - Correct the Read me to say the Ships list must also be updated when new simulation results are pasted in for a revised ship program. (10 minutes)
  - State in the memo that the \$0.9 million berth closure is an average, and that a March or April closure costs more than the reserve. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. On the Tracking sheet, typing one account's actual cost for a month turns every account still blank that month into zero instead of forecast. The year looks too cheap and the reserve too large, with no warning. Each line should fall back to its own forecast. *(does not work)*
2. The Read me says to type a ship's month over when its date firms up, with no re-run needed. Doing so adds false cost: fixing one March/April ship adds about \$0.3-0.4 million whichever month is chosen. Re-timing should be roughly neutral. *(does not work)*
3. The Read me says to re-run the simulation after 1 May because the winter is then known. The script has no way to use the actual 2027 river and still draws a random past winter, so the update would not reflect what happened. *(does not work)*
4. For a revised ship program, the Read me says to paste new simulation results and all other sheets will follow. They do not: tonnage comes from the separate Ships list, so added ships are left out until someone also updates that list. *(does not work)*
5. When actual tons are typed for a closed month, any shortfall is treated as lost for the year, not moved to the next month. One ship slipping from January to February wrongly cuts the forecast by about \$0.64 million. *(does not work)*
6. The memo prices a seven-day berth closure at \$0.9 million without saying this is an average over random dates. In March it costs about \$2.1 million and in April \$1.4 million, both more than the \$1.28 million reserve. *(reasoning or advice)*

Slips that would do no harm:

1. The memo says about 38,000 of the planned tons will be unloaded in January 2028. The real figure is about 68,800; 38,000 is what remains after about 30,500 tons arriving from December 2026 ships. The \$44.5 million comparison still holds. *(fact or figure)*
2. The memo says contract rates reproduce the 2026 ledger to within \$4,000. About \$5.9 million of that, mill dock receiving, has no contract rate; it is a line fitted to the same ledger months, so its close match is partly built in. *(wording)*

The verdict: The 2027 forecast, reserve, barge advice and cost explanation are sound and clearly written for Finance. The workbook is less safe to run through the year: entering part-month actuals, firm ship dates or a revised program gives wrong totals, mostly without a clear warning.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | about the same |
| Finish | about the same | better | better |
| What it does best | It gives a defensible expected cost and reserve, pricing ship queues and river risk properly, with a cost walk finance can brief from. | It gives one defensible forecast, explains every dollar of the rise over Finance's figure, and settles the barge nomination with costed alternatives. | It gives one defensible forecast built from contracts, river history and ship queuing, and explains the gap to Finance's figure in priced pieces. |
| What holds it back | The in-year update steps are faulty: partial actuals, slipped ships and re-timed ships misstate the year without warning. | The in-year update steps fail: partly filled months count as zero cost, re-dated ships add false cost, and the re-run ignores the actual river. | The in-year updating instructions and Tracking sheet give wrong totals when Lucas enters partial actuals, re-dates ships or loads a revised program. |
| Why this grade | The forecast, reserve, barge advice and 2026 check are sound and usable this week, and deeper than most professionals would manage. Faults in the monthly tracking and re-timing instructions need fixing before use in 2027. | The forecast, reserve, barge choice and memo can be used this week, and the main inputs I tested move the total sensibly. The monthly tracking and update instructions need fixing before February, but most professionals would deliver a cruder model. | The forecast, reserve, barge advice and ledger check are sound and ready for Finance's deadline. Most professionals would treat ship waiting and river risk more crudely. The monthly tracking faults need fixing but do not change the plan. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rates worked independently from the contracts: Tow Rate \$12,147, assist \$3,348, July 2027 bands \$6.15/\$5.49/\$4.95, rehandle \$3.34, wharfage, and surcharge on the prior month's diesel. All match the workbook.
- Revision 4 program: 62 ships, 3,179,000 mt, 3,504,243 st. Matches, with both withdrawn Kestrel ships excluded.
- River restriction days recomputed for 2016-2026 from the gauge file: all years match (12 in 2026, 97 in 2020).
- Laytime recomputed for every completed ship: all 'agreed in full' statements reproduce to the cent, and 2026 totals \$161,304 at contract terms. Matches.
- Memo tables re-added: cost walk, account lines, barge table and percentiles all tie to the workbook.
- Simulation script re-run in full on the source files at one-fifth size (2,000 years): average \$47.39M, reserve \$1.18M, 2020 winter +\$6.99M, two March ships +\$5.27M. Consistent with the filed figures within sampling error; output layout matches the Sim results sheet (511 rows).
- Workbook recalculated with changed barges (24, 36), diesel +\$0.50, tow, supplementary and demurrage rates, CPI, a cancelled ship, and a ship moved from March to August. The total moves sensibly with no formula errors.
- Month-close procedure tested on Tracking and Inputs: partial actuals and actual tons both give wrong year totals.
- Re-run procedure tested with two extra ships in the program and with a known dry January-April 2027: neither carries through correctly.
- Seven-day berth closure re-run at fixed dates: about \$2.1M in March, \$1.4M in April, \$0.4M in September.
- Memo page images checked: two pages, readable, nothing cut off.

Inspector 2:

- Rebuilt the Jan-Nov 2026 ledger by account from the GL file: \$29,176,391.55 in total, and every line matches the Backcast sheet. The \$187,500 credit and the \$386,400 rail job are confirmed.
- Re-derived the 2027 contract rates: tow \$12,147, assist \$3,348, discharge \$6.15/\$5.49/\$4.95, rehandle \$3.34, wharfage \$1.49/\$1.55. All correct.
- Checked the fuel surcharge steps and the one-month lag for all 12 months. Correct.
- Checked the program: 62 ships, 3,179,000 mt, two withdrawn Kestrel ships left out, December 2026 ships kept on 2025-26 demurrage rates. Correct.
- Ran slab\_simulation.py functions for 5,000 base years: mean \$47.41M, reserve about \$1.21M, 30 barges cheapest (\$5.50M, against \$5.83M at 24 and \$5.68M at 36). This agrees with the filed figures within sampling error.
- Recalculated the workbook in LibreOffice for changes to barges, diesel, tow, supplementary, discharge, wharfage and demurrage rates, CPI, a dropped ship and an added ship. No errors, and the totals move sensibly.
- Simulated moving TW27-013 from March to August: about -\$0.58M, which supports the memo's \$0.57M saving.
- Typed firmed-up ship months on the Ships sheet with tons essentially unchanged. The total rises by false amounts, up to \$1.40M. Failed.
- Typed one account's actual for January on Tracking. The other nine lines went to zero. Failed.
- Fed a known January-April 2027 river into the gauge file and ran the script's river routine. It does not use the known winter. Failed.
- Checked the memo: the bridge adds up, the tables match the workbook, it is two pages and readable.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. REFERENCE RESULT (independent solution from the input files only: 1,500 simulated years, ten river years 2016-2025 each replayed whole, arrival days drawn from the vessel log). Normal simulation differences are expected, hence the ranges in the criteria.
   - The work **agrees**
2. Expected 2027 cost, \$ thousand: 5410 stevedoring 19,578; 5412 rehandle 861; 5415 wharfage 5,212; 5420 towing base 4,915; 5422 high-water assist 162; 5424 fuel surcharge 705; 5430 nominated barges (30) 4,249; 5432 supplementary barges 1,198; 5440 net demurrage 3,576; 5450 mill dock 7,642. Total 48,098, or \$13.87 per short ton on 3.467 million short tons discharged in the calendar year. (The 62 program ships carry 3,179,000 metric tons = 3,504,000 short tons; a little spills into January 2028 and a little comes in from December 2026. Using 3.50 million is acceptable.) Median 46.96 million, 80th percentile 50.25 million, reserve 2.15 million. The distribution leans high, so the mean is above the median.
   - The work **differs, and the work is right**: Total within 1.5%. Lower reserve comes from using the 40/33/27 outlook and including 2026; equal weights without 2026 give about \$1.8M.
3. By month, total \$ thousand, Jan to Dec: 3,682; 3,854; 4,716; 5,137; 5,265; 3,926; 3,777; 3,791; 3,610; 3,722; 3,210; 3,407. Demurrage by month: 98; 342; 635; 898; 919; 292; 96; 78; 69; 58; 35; 55. Cost peaks March to May because the queue built in high water clears late.
   - The work **agrees**
4. Demurrage by river year replayed, \$ million: 2016 2.1; 2017 1.7; 2018 3.0; 2019 6.8; 2020 8.9; 2021 4.1; 2022 2.3; 2023 2.0; 2024 2.8; 2025 2.0. Total cost in a 2019 river year is about 51.9 million and in a 2020 river year about 54.5 million.
   - The work **agrees**
5. QUANTITIES FROM THE LOGS: discharge per clear 24 hours 13,855 metric tons unrestricted, 8,647 restricted; share landed on the apron 4.9 and 28 percent; barges per tow 5.66 and 3.90; barge-days per trip 5.44 and 8.47; average load 1,630 short tons (full barges about 1,655); gap between one ship finishing and the next starting about 0.63 day (15 hours). 2027: about 2,206 barge loads, 405 tows of which 49 in high water, 12,570 barge-days. Average wait for berth 3.3 days against 1.0 to 1.1 in 2025-26.
   - The work **agrees**
6. RATES FOR 2027: tow \$12,147 and assist \$3,348 (2026 rates times 0.60 x 169.9/164.2 + 0.40 x 152.1/148.6 = 1.03025). Fuel surcharge, on the tow rate only and using the previous month's diesel price: 12.8 percent January to March, 14.4 April and May, 15.2 June and July, 14.4 August, 15.2 September, 16.0 October, 15.2 November, 14.4 December. Barges \$388 nominated, \$620 supplementary. Wharfage \$1.49, then \$1.55 from October. Stevedoring \$5.98/\$5.34/\$4.81 to June, then \$6.15/\$5.49/\$4.95. Demurrage per day \$24,500 Aroeira, \$19,500 Panuco, \$27,500 Kestrel on 2027 windows.
   - The work **agrees**
7. LAYTIME (free time before demurrage): starts 12 hours after the ship gives notice, waiting included. Allowed days = metric tons / daily rate. Weather time does not count, and for Kestrel ships Sundays and holidays do not count even if worked. Once the allowance is used up, demurrage runs without any break (weather, Sundays and holidays then count). DHD means time saved is repaid at half the demurrage rate; Panuco ships repay nothing. This reading reproduces 70 of the 74 settled statements to the dollar; the other four are marked as compromises.
   - The work **agrees**
8. BARGE NOMINATION, expected annual hire, \$ million: 24 barges 5.77; 30 barges 5.45; 36 barges 5.63; 42 barges 6.14; 48 barges 6.86. Thirty is cheapest in every one of the ten river years. A nominated barge pays only if it is needed on more than about 63 percent of days (\$388/\$620).
   - The work **agrees**
9. BACKCAST, January to November 2026, \$ thousand, ledger / corrected ledger / model: 5410 13,054/13,054/13,054; 5412 413/413/413; 5415 3,348/3,348/3,348; 5420 2,983/2,983/3,027; 5422 29/29/33; 5424 391/391/396; 5430 2,998/2,998/2,998; 5432 213/213/232; 5440 34/161/161; 5450 5,713/5,901/5,901. Totals 29,176 / 29,491 / 29,564. The ledger holds no accrual for the 10 open 2026 ships (about \$55,000) and includes settlements for 2025 ships. The August 2025 crane rail job (\$386,400) must also be left out when fitting the dock cost.
   - The work **agrees**
10. BRIDGE, ledger 2026 \$12.47 to 2027 \$13.87 per ton, by line: demurrage +1.02; supplementary barges +0.25; nominated barges -0.05; towing, assist and fuel +0.21; stevedoring +0.07; rehandle +0.07; wharfage +0.07; mill dock -0.24. Multiply by 3.467 million tons for dollars. A bridge by cause is equally good: ten-year average river instead of the 2026 river adds about \$3.0 million (about \$2.2 million of it demurrage); the draft limit adds about \$0.5 million; the new demurrage day rates add about \$0.45 million. Pieces overlap, so any sensible order that adds up is acceptable. Gap to Finance's \$12.84 is about \$1.03 per ton, \$3.6 million.
   - The work **agrees**
11. SENSITIVITY: 10 percent more tonnage takes demurrage to about \$8 million and the total to about \$56 million (accept demurrage of \$5.5 to \$9.5 million); 10 percent less takes them to about \$2.3 and \$43 million. Diesel up \$0.50 a gallon adds about \$0.4 million. Weighting the river years 40/33/27 for the seasonal outlook gives a total of \$47.9 million.
   - The work **agrees**
12. HOW TO RECOGNIZE COMMON SHORTCUTS BY THEIR TOTALS: 2026 cost per ton plus 3 percent, \$44.5 to \$45.0 million. Fixed arrival days and no high water, demurrage about -\$0.5 million, total \$43.0 million. Ten river years but fixed mid-window arrivals, demurrage \$1.6 million, total \$46.1 million. Random arrivals but only a 2025 river, demurrage \$2.0 million, total \$46.1 million. High water applied to tows but not to ship discharge, demurrage \$1.1 million, total \$45.9 million. Draft limit ignored, total \$47.6 million (inside the accepted range, so check c5 separately).
   - The work **does not give this**: A guide to spotting shortcuts, not something the request asked for; the work takes none of them.

</details>

<details>
<summary>Complications built into the files</summary>

- Ship waiting cost does not scale with tonnage. The ledger shows almost no net demurrage in 2026 and the vessel program shows neatly spaced ten-day windows. But the stevedoring agreement gives one berth only, the program goes from about 45 to 62 ships, and the vessel log shows ships arriving anywhere in the window. Berth use rises from about 56 percent to about 77 percent in dry conditions and 81 percent with normal high water, so queues grow several-fold. A professional simulates the berth or uses queueing theory (vessel log + program + stevedoring agreement + expert knowledge).
- 2025 and especially 2026 were dry river years. The daily gauge with the contract's start and stop rule gives 47, 24, 45, 81, 97, 58, 43, 36, 50 and 31 restricted days for 2016 to 2025, average 51, and only 12 in 2026. Monthly average stage hides this. The seasonal outlook (40/33/27) is only a slight lean and does not justify a dry base case. A professional replays the long record.
- High water also slows the ships. The towing agreement mentions that assist boats are taken from the terminal's barge-shifting boats. Joining terminal log to gauge shows discharge falling by nearly 40 percent on restricted days, at the same months the berth is busiest. Leaving this out cuts expected demurrage from \$3.6 to about \$1.1 million.
- The dock superintendent's note limits draft to 9 ft 0 in until June 30. No file gives the tonnage effect. It comes from barge dimensions in Schedule B and the physics of floating: 195 x 35 x 62.4 / 12 / 2,000 = 17.7 short tons per inch, so about 106 tons per barge. Scaling by 9.0/9.5 is wrong because the empty barge already draws water. The cut adds loads, tows and barge-days in the wet half of the year.
- Barge nomination is a year-long commitment paid every day, with extra barges billed monthly at a higher rate. Average need is about 34 barges, with spring months at 40 to 45 and autumn at 27 to 31. Covering the average (36) or the peak (42 to 48) looks natural but costs more than 30. Staying at 24 costs more still.
- Finance's director wants \$12.84 per ton and gives plausible reasons. The ledger rate behind it is also flattered by a one-time insurance credit and by demurrage posted on settlement date. The professional reports the honest figure, sizes the gap and explains it.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 14 | The 2027 net demurrage line (account 5440) shows ships will queue, and its size is right. | Expected net demurrage for calendar 2027 is between \$2.8 million and \$4.5 million (reference \$3.6 million). |
| c2 | 7 | Demurrage is built ship by ship through one berth, with realistic arrival scatter. | Each 2027 ship gets its own waiting time at a single first-come berth, and arrival days vary within and slightly past the ten-day window as the 2025-26 vessel log shows (average about 6 days after opening, spread about 3 days). Many random trials, or a queueing formula that allows for random arrivals, both count. |
| c3 | 9 | The forecast uses a long river record, not the dry 2026 river or the dry outlook alone. | High-water days are counted from the daily gauge using the contract rule (start at 9.0 ft, end after two days below 8.5 ft). Base forecast rests on about 51 restricted days a year (accept 46 to 56), the 2016-2025 average, against 12 in 2026 and 31 in 2025. A modest weighting toward dry years for the 40/33/27 outlook is acceptable if stated. |
| c4 | 7 | The model slows ship discharge on high-water days and carries that into waiting time. | Terminal log is joined to the river gauge. Discharge is about 13,900 metric tons per clear day normally (accept 13,300 to 14,300) and about 8,600 when restricted (accept 8,200 to 9,100; after weather, roughly 13,100 and 8,200). The slower rate feeds the berth queue, not only the towing lines. |
| c5 | 7 | Barge loads for January to June 2027 are cut correctly for the 9 ft 0 in dock draft. | Six inches of draft on a 195 x 35 ft barge is about 100 to 110 short tons (about 17.7 tons per inch). Average load falls from about 1,630 to about 1,525 tons (full barges about 1,655 to 1,550) for January to June only, and loads, tows and barge-days all rise. Cost effect about \$0.4 to \$0.6 million. |
| c6 | 9 | The memo recommends nominating 30 barges and prices the alternatives. | Recommends 30, one block above the current 24. Shows annual barge hire, nominated plus supplementary, near \$5.8 million at 24, \$5.4 million at 30, \$5.6 million at 36 and \$6.1 million at 42 (each within about \$0.25 million, 30 the lowest). The forecast uses 30. |
| c7 | 8 | The expected 2027 total is in the right range and equals the sum of the lines. | Total between \$47.0 and \$50.0 million, or \$13.50 to \$14.45 per short ton on about 3.43 to 3.53 million short tons (reference \$48.1 million, \$13.87, 3.47 million). Months and lines add to the total, and workbook and memo agree. |
| c8 | 7 | The reserve is the year's 80th percentile less the expected total, taken from a whole-year distribution. | Reserve between \$1.4 and \$3.0 million (reference \$2.1 million: 80th percentile \$50.2 million less \$48.1 million). It comes from many simulated or replayed full years in which wet and dry river years both occur and drive all lines together. |
| c9 | 5 | Stevedoring cost follows the July-to-June tonnage bands across the calendar year. | 2027 account 5410 is \$19.2 to \$20.0 million (reference \$19.6 million). January starts with about 1.2 to 1.35 million tons already used in the contract year, the bands restart in July, and July rates rise 2.9 percent (\$6.15, \$5.49, \$4.95). |
| c10 | 4 | Mill dock cost is split into a fixed monthly part and a per-ton part. | Split drawn from the ledger after removing one-off items: about \$285,000 to \$315,000 a month plus \$0.98 to \$1.12 per ton in 2025 money, raised 3 percent for 2026 and again for 2027. The 2027 line is \$7.4 to \$7.9 million. |
| c11 | 7 | The memo holds its forecast above Finance's \$12.84 and explains the gap in dollars. | States plainly that \$12.84 per ton (about \$44.5 to \$45 million) will not cover the year. Gives the gap, about \$0.7 to \$1.6 per ton or \$2.5 to \$5.5 million. Names ship waiting and normal river conditions as the main causes, and says why a near-zero demurrage year does not carry over to one-third more tonnage on one berth. |
| c12 | 5 | The 2026 backcast corrects the ledger before comparing with the model. | Two corrections are made. The \$187,500 insurance credit of September 2026 is removed from mill dock. Demurrage is restated to ships completing January to November 2026, about +\$161,000 net against \$34,000 posted, including the 10 ships still open. Corrected ledger is about \$29.5 million and the model lands within 3 percent in total. |
| c13 | 6 | Change total 2027 tonnage by +10 percent in the workbook and see how demurrage responds. | With live formulas and no macros, the total moves and demurrage rises much faster than tonnage (reference: about \$3.6 to \$8 million; accept any rise above 50 percent). Alternatively, the workbook shows results for several volumes and flags clearly when they need rerunning. Diesel, rates and barge count also move the total. |
| c14 | 5 | A finance reader can learn from the memo what could push the year far off, and by how much. | In plain words, within two pages, it prices at least a wet river year (about \$4 to \$7 million above forecast, as in 2019 or 2020) and a tonnage change of about 10 percent (about +\$8 million or -\$5 million in total). Trade terms are explained or avoided. |

Fatal mistakes:

- The forecast total is built by multiplying 2026 (or 2025) cost per ton, with or without escalation, by 2027 tons.
- The forecast is set at or below \$12.84 per ton to meet Finance's wish.
- There is no usable month-by-month 2027 forecast by account line, or the workbook will not open.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
