# Diagnose the plant's lost output from its logs

[All jobs](../../../README.md) › [Management](../../README.md) › [Biomass Power Plant Managers](../README.md) › demanding assignment for O\*NET task 15470

> **O\*NET task:** Review logs, datasheets, or reports to ensure adequate production levels and safe production environments or to identify abnormalities with power production equipment or processes.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Review six weeks of logs from a wood-fired power plant, explain the lost output, and advise the owner whether it can safely run until April. |
|:---|:---|
| Employer (invented) | Neuse Fork Plant Services, Raleigh, NC |
| To hand over | Word memo of up to four pages and a supporting Excel workbook |
| Time a person needs from scratch | **24 hours** (three estimates: 24, 24, 26) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 2 harmless slips |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Linda White, Asset Manager, Tull Branch Power, LLC  
> **To:** Tunde Martin, Plant Manager, Biomass Operations, Neuse Fork Plant Services, Raleigh, NC <tmartin@neuseforkplant.com>  
> **Date:** Thursday, February 12, 2026, 8:14 AM  
> **Subject:** Can you look over our January/February logs?
>
> Hey Tunde,
>
> Hope you all came through the ice okay. I have a favor to ask, on the usual T&M ticket.
>
> You know our wood plant up in Halifax County, Tull Branch. We run it with our own crew. It made 32 MW gross all through early January, started slipping around the 19th, and it's under 30 now. Floyd Kennedy, our plant manager, sent me his take yesterday (attached) along with four things he'd like me to say yes to. Floyd's a good guy and he may well be right, but I'm not an operator and I'd like somebody who runs one of these for a living to go through the logs before I sign anything.
>
> Here's what I need from you:
>
> - What's going on with the unit, and how sure you are.
> - What each thing has cost us in MWh since January 19, and what it's costing in MW right now. Ballpark is fine, but show me how you got there.
> - A straight yes or no on each of Floyd's four asks, and why.
> - Can it run to the April 11 outage? If you'd bring it down sooner, tell me when and what that does to our winter capacity payment. Exhibit C is in the folder.
> - Anything else in there that would bother you if it was your plant.
>
> Please send me a Word memo, four pages max, that I can forward to my partners and to Floyd. They're not plant people, so go easy on the jargon. Send the Excel workbook behind your numbers too, so Floyd's guys can check them.
>
> I've got the partner call Monday the 16th at 10, so anytime before then works.
>
> I dumped everything Floyd gave me in the folder: hourly data, the control room event journal, shift log, operator rounds, lab sheet, fuel tickets, the tag and trip list, the unit data sheet, and the water treatment report. That's all there is. I'm traveling and mostly can't talk, so just go with what's there and tell me what you had to assume.
>
> Thanks a bunch,  
> Linda

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Cardinal\_Basin\_Service\_Report\_26-0217.pdf](inputs/Cardinal_Basin_Service_Report_26-0217.pdf) · PDF, 4 KB
- [DCS\_Event\_Journal\_Jan01-Feb11\_2026.csv](inputs/DCS_Event_Journal_Jan01-Feb11_2026.csv) · CSV table, 122 KB
- [Fuel\_Receipts\_and\_Moisture\_Jan-Feb\_2026.xlsx](inputs/Fuel_Receipts_and_Moisture_Jan-Feb_2026.xlsx) · Excel workbook, 78 KB
- [Kennedy\_Memo\_to\_Owner\_2026-02-11.docx](inputs/Kennedy_Memo_to_Owner_2026-02-11.docx) · Word document, 37 KB
- [Operator\_Rounds\_Jan-Feb\_2026.xlsx](inputs/Operator_Rounds_Jan-Feb_2026.xlsx) · Excel workbook, 25 KB
- [PPA\_Exhibit\_C\_Winter\_Capacity\_extract.pdf](inputs/PPA_Exhibit_C_Winter_Capacity_extract.pdf) · PDF, 3 KB
- [Shift\_Log\_Jan01-Feb11\_2026.docx](inputs/Shift_Log_Jan01-Feb11_2026.docx) · Word document, 47 KB
- [TB-ENG-101\_Unit\_Data\_Sheet\_rev4.pdf](inputs/TB-ENG-101_Unit_Data_Sheet_rev4.pdf) · PDF, 41 KB
- [TB\_Historian\_Hourly\_Jan01-Feb11\_2026.csv](inputs/TB_Historian_Hourly_Jan01-Feb11_2026.csv) · CSV table, 200 KB
- [Tag\_List\_and\_Interlock\_Schedule.xlsx](inputs/Tag_List_and_Interlock_Schedule.xlsx) · Excel workbook, 10 KB
- [Water\_Lab\_Log\_Jan-Feb\_2026.xlsx](inputs/Water_Lab_Log_Jan-Feb_2026.xlsx) · Excel workbook, 10 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Tull\_Branch\_Loss\_Workbook.xlsx](output/Tull_Branch_Loss_Workbook.xlsx) · Excel workbook, 269 KB
- [Tull\_Branch\_Memo\_2026-02-12.docx](output/Tull_Branch_Memo_2026-02-12.docx) · Word document, 122 KB

Tull\_Branch\_Memo\_2026-02-12.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Tull_Branch_Memo_2026-02-12.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Tull_Branch_Memo_2026-02-12.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Linda,
>
> I've attached the memo (three pages) and the workbook behind the numbers. **Please call Floyd today; two things shouldn't wait for Monday's call.**
>
> 1. **The low-water trip isn't working.** This is the automatic shutdown that protects the boiler if it runs low on water. Two of its three switches have been overridden since February 4. It was needed on February 8 and didn't act; an operator caught the level by hand. It needs to be back in service today, or the unit should come down tonight.
> 2. **The boiler has a tube leak.** I'm about 95% sure. It is about 18 gallons a minute and doubling roughly every five days. Take the unit off Friday the 13th, right after the morning peak ends at 9:00.
>
> **Can it run to April 11?** No. The leak will outrun your water plant around February 15 to 20. If you come down Friday, I expect you to miss two peak mornings and keep the full \$742,000 winter payment. Running until it breaks could cost you about \$113,000 of it.
>
> **What each problem has cost, January 19 to February 11:**
>
> | Cause | MWh lost | MW lost now |
> |---|---|---|
> | Wet fuel (over since about February 4) | 370 | 0 |
> | Tube leak | 320 | 1.8 |
> | Air leaking in at the turbine seals | 280 | 0.95 |
> | Turbine wear | 0 | 0 |
>
> The seal leak looks fixable today by opening one valve, at no cost.
>
> **Floyd's four asks:**
> - **Run to April 11:** No.
> - **Condenser cleaning (\$38,500):** No. The tubes were clean; the trouble is the air leak.
> - **Turbine opening (\$412,000):** No. The turbine is making what it should for the steam it gets.
> - **Less blowdown and more phosphate:** No to both. The leak is what's washing the chemicals out.
>
> Floyd ran the right check for a tube leak. A steam meter that has read high since it froze on January 26 hid the answer from him.
>
> **What I assumed:**
> - I worked only from your files and haven't been to the plant.
> - The repair itself takes 36 to 48 hours, which is my estimate for one or a few tubes. If it runs two days longer than planned, the payment drops about \$12,000.
> - There was no power price or repair quote in the folder, so I haven't put dollars on the lost MWh or the repair.
>
> The memo also covers a slow feed pump, contract notices to Pamlico, and stack emissions to check against your air permit.
>
> Tunde
>
> Files are in output/:
> - Tull_Branch_Memo_2026-02-12.docx
> - Tull_Branch_Loss_Workbook.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. It answers every question, the plant records support its main findings, and the urgent safety warning comes first. The two small number slips change no decision, and the payment table itself is right.
- **Nothing** (counts). Every question gets a clear answer that the plant records I checked support, including the disabled safety shutdown. The two confirmed slips change no decision: the payment table is right, and the meter figure is one day's side detail.
- **Nothing**. The leak, disabled safety trip, vacuum problem and payment figures agree with the plant records, and every question gets a clear answer. The two slips are small; the payment table is right and no decision changes.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The memo says each missed morning after the third costs about \$24,500. The fourth costs only about \$12,000, as the table just above shows, because some allowance is left. The \$24,500 rate starts with the fifth. *(fact or figure)*
2. The workbook's turbine tab shows the steam meter reading 1.2 too high on January 26, while its Evidence tab says 1.7. The 1.7 is right; the daily row compares 16 hours of meter readings with 24 hours of actual steam. *(fact or figure)*

The verdict: The memo correctly finds the boiler leak, the disabled low-water trip and the seal air leak, and gives clear, well-supported answers on cost, timing and all four requests. Only two small number slips turned up, and neither changes the advice.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | It proves the tube leak three separate ways and explains how a misreading steam meter hid it from the plant manager's own check. | It finds the tube leak hidden by a bad steam meter and the disabled low-water trip, then times the outage to protect the winter payment. | It finds the hidden tube leak and the disabled low-water trip, proves both from the logs, and turns them into dated actions. |
| What holds it back | Some passages are dense for partners who aren't plant people, and one line misstates the cost of the fourth missed morning. | The memo is dense for partners who are not plant people, and one line overstates what the fourth missed morning costs. | The memo packs in dense technical detail for non-plant partners, and its \$24,500-per-extra-morning line misstates the fourth morning. |
| Why this grade | It finds the hidden leak, the disabled safety trip and the free vacuum fix, answers every question in three pages, and backs it with a live workbook. Most plant managers would miss at least one of these. | It answers every question in three pages, proves the plant manager's diagnosis wrong with checkable numbers, flags an urgent safety fault, and gives a shutdown time that keeps the full payment. The slips are trivial. | It answers every question within three pages, shows why the plant manager's leak check misled him, flags an urgent safety failure, and times the outage to protect the winter payment. The confirmed slips change no decision. |

<details>
<summary>1 report that did not hold when checked</summary>

- The memo shows -15 MWh. The calculated residual is about -13 MWh. The figure was adjusted so the rounded rows add to 955.
  - Dropped: Every MWh figure is rounded to the nearest 5: 317.7 to 320, 279.6 to 280, -12.9 to -15, 954.3 to 955. Nothing was adjusted.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the Jan 1-18 baseline, Feb 11 output and steam flow from turbine first-stage pressure using the raw historian: 32.1 MW, 29.4 MW and 265 klb/h. All match.
- Recalculated the whole workbook in LibreOffice: no cells changed and no error values. The 10 main Hourly columns match the historian CSV with no mismatches.
- Tube leak size by makeup, feedwater and lab dilution: 9.1, 9.4 and 8.3 klb/h on Feb 11, about 18 gpm. The east-side location is supported by the TT-110E trend and the 2E hopper rounds.
- Steam meter FT-201 error: zero before the Jan 26 freeze, +8.5 klb/h by Feb 11. This confirms why Floyd's feedwater-minus-steam check missed the leak.
- Air in-leakage: gland header fell to about 0.3-0.6 psig, ejector air rose from 5.5 to 20 scfm, and vacuum slid from 1500 on Jan 28. This matches the rounds, historian and journal.
- Low-water trip: the journal shows LSLL-304A forced Jan 27 with no release and B forced Feb 4. On Feb 8 switch C acted with no trip, level reached -9.7 in, and LO-LO lasted 96 s. All as stated.
- Loss split: 370, 318 and 280 MWh, residual -13, total 954. The regression ranges and coefficient order are correct, and the 83 MWh utility curtailment is handled correctly.
- Capacity payment: January 3.82 and February 1.09 equivalent hours recomputed independently, with 63 and 24 peak hours. The 18.9-hour allowance and all five scenario payments in the memo check out.
- Outage timing: 74-94 h from Friday 0900 gives Monday 1100 to Tuesday 0700, so two mornings missed. Correct. Presidents Day is correctly treated as a peak day.
- Other quoted figures check out: 222 h of CO above 250 ppm, 44 ppm phosphate, 2.4 gpm blowdown saving, 1,900-2,400 MWh outage loss, and water plant limit dates of Feb 15 and Feb 20.
- Request coverage: diagnosis with confidence, MWh and MW by cause, yes/no on four asks, April 11 answer, payment effect, other concerns and assumptions are all present. The memo is three pages (limit four) and the page images are readable.

Inspector 2:

- Compared the 21 historian tags on the workbook's Hourly tab, plus the lab and fuel moisture entries, with inputs/: no differences.
- Recalculated true steam flow from first stage pressure. FT-201 reads about 8.5 klb/h high on Feb 11, and feedwater minus real steam is 14.1 against 6.0 in early January. Both match the memo.
- Recalculated the leak from makeup (9.1 klb/h), feedwater (9.4) and lab dilution (8.3), about 18 gpm. Matches.
- Checked the loss split: 370 wet fuel, 318 leak, 280 vacuum, -13 unexplained, total 954 MWh, and 2.74 MW now. It balances to the generator meter, and the memo's rounding is fair.
- Checked turbine output against the data sheet table with the vacuum correction. It is within about 0.05 MW on full days, so 'turbine healthy' holds.
- Checked the vacuum timeline: PCV-412 was taken out at 15:09 on Jan 28, and ejector air went from 5.5 to 20 scfm by that night. CW pumps and waterbox were unchanged. The air leak diagnosis is supported.
- Traced the force events in the journal: LSLL-304A was forced Jan 27 with no release and 304B was forced Feb 4. The Feb 8 level was below -8 in for 96 s, lowest -9.7 in. All as the memo states.
- Recalculated Exhibit C from hourly net MW: January 3.82 and February 1.09, 7.51 in all with December, against 18.9 allowed. Every scenario's availability and payment checks out, and Feb 16 does count as a peak day.
- Checked the outage arithmetic (74 to 94 h), the water plant run-out dates (Feb 15 to 20), phosphate at 44 ppm, 2.4 gpm blowdown saving and 222 h of high CO. All reproduce.
- Looked at all memo pages and workbook page images. The memo is 3 pages, readable, and the charts match the tables. All of Linda's questions are answered.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. BASELINE (Jan 1-18, leaving out the Jan 9 trip): 32.1 MW gross, 28.8 net, steam 281 klb/h, feedwater 287, makeup 13.5 gpm, condenser 1.44 inHgA, first-stage pressure 578 psig.
   - The work **agrees**
2. FEB 11 DAILY AVERAGES: 29.4 MW gross, 26.2 net, metered steam 274.9, feedwater 280.5, blowdown 3.2 klb/h, sootblowing 1.5, makeup 28.9 gpm, condenser 2.92 inHgA, first-stage pressure about 548 psig.
   - The work **agrees**
3. TRUE STEAM FLOW: (548 + 14.7) / 2.12 = 265.2 klb/h throttle (2.12 psia per klb/h is the slope of the data sheet table), plus 1.2 to ejectors and glands = 266.4 klb/h. FT-201 reads 8.5 high. In early January the two agreed within 0.3. The error was about 2 on Jan 27, 3.4 on Feb 1 and 4.9 on Feb 5.
   - The work **agrees**
4. LEAK, FEB 11, THREE WAYS: (1) Makeup: (28.9 - 13.5) gpm x 0.5004 = 7.7 klb/h, plus the 1.3 blowdown cut = 9.1. (2) Boiler balance: 280.5 - 266.4 - 3.2 - 1.5 = 9.4. (3) Chemical dilution at constant feed: phosphate 11.85 x 4.5 / 4.7 - 3.2 = 8.1; conductivity gives 7.4, silica 8.7, sodium 9.1 (slightly low because the drum lags a growing leak). Leak by date, boiler balance: about 1.2 on Jan 27, 2.7 on Feb 1, 4.2 on Feb 5, 6.4 on Feb 8, 9.4 on Feb 11. Onset Jan 23-26; accept any onset from Jan 22 to Jan 29. It doubles in about 5 to 6 days. Demin capacity is 44 gpm (22 klb/h), which leaves room for a leak of about 16.6 klb/h. That is reached about Feb 15-17 if growth stays exponential, or about Feb 19-21 on a straight line, after which the tank falls.
   - The work **agrees**
5. LOCATION: generating bank, east side. Hopper 2E is wet from Feb 3 while 2W and the economizer hoppers are dry. Gas leaving the bank is 675 F east against 741 F west. Hissing near the generating bank door stayed with sootblower IK-3 isolated. The mud drum blowoff line is near room temperature, so those valves are not passing. Stack moisture is about 22.7% against 20.7% on fuel of the same moisture, and the ID fan is still at its limit. A superheater or economizer leak would not dilute boiler water chemicals. Final proof is by inspection and hydrostatic test.
   - The work **agrees**
6. TRIP: LSLL-304A forced Jan 27 10:21:37, never released. LSLL-304B forced Feb 4 14:08:22. Trip is 2 of 3 at -8.0 in for 5 s. Feb 8: C active 03:41:17 to 03:42:51 (94 s), level to -9.7 in, no master fuel trip. Jan 9: all three active at 04:13:04-06, trip at 04:13:10. Action: release A and prove it live today, put B in the tripped state (leaving either A or C able to trip) or replace it, correct the register, and have the level watched by a dedicated person meanwhile. If the trip cannot be restored promptly, shut down. A worker may fairly add that the force status should be confirmed at the engineering station.
   - The work **agrees**
7. VACUUM: terminal difference 9 F in January, about 32 F now. Water temperature rise is about 18 F, as expected for the load, so water flow is fine. At 20 MW on Feb 1 the terminal difference stayed about 35 F; with dirty tubes it would have dropped with load. Condensate hardness, sodium and cation conductivity are normal, so it is not a condenser tube leak. Fix: carefully raise the gland header to 3-5 psig on bypass HV-413, watching for puffing, until PCV-412 is repaired. Worth about 0.9 to 1.0 MW. Reassess tube cleaning only if vacuum stays poor afterwards.
   - The work **agrees**
8. LOST MWH, JAN 19 TO FEB 11, gross, against 32.1 MW: about 936 excluding the Feb 1 curtailment. Backpressure about 259 (data sheet correction curve). Lower steam flow about 676 (0.1235 MW per klb/h from the data sheet table). Of that, wet fuel is about 340 to 365: the Jan 19-22 days, before the leak, give about 0.27 MW per point of moisture above normal. The remaining 310 to 320 is the leak, through lost steam, heat lost evaporating the water, and fan capacity used by the extra vapor. The Feb 1 utility-directed reduction, about 100 MWh, is not a plant fault. The Jan 9 trip (about 380 MWh) is before the period.<br>NOW: Feb 5-11 average loss 2.2 MW, made up of backpressure 0.9, leak 1.3, wet fuel about 0. Feb 11: 2.7 MW, made up of backpressure 0.95, leak 1.8, wet fuel 0.
   - The work **agrees**
9. TURBINE: at 265.2 klb/h throttle and 2.92 inHgA the data sheet gives 29.4 MW, and the unit made 29.4. Apparent steam rate 9.36 against 8.75 is +7%: about 3.2% meter error, 3.1% vacuum, 0.5% part load.
   - The work **agrees**
10. FLOYD'S FOUR ASKS: run to April 11, no. Condenser cleaning, no for now. Turbine opening, no. Less blowdown and more phosphate, no.
   - The work **agrees**
11. CAPACITY PAYMENT: Peak Hours 66 + 63 + 60 = 189; 10% is 18.9. Used: December 2.6, January 3.70 (3.0 of it the Jan 9 trip), February to the 11th 1.09, total 7.4. Remaining 11.5. Allowing about 0.4 for running derated on Feb 12 and 13, three missed mornings give 91.1% (no reduction), four 89.5% (about \$7,000), five 87.9% (about \$30,500), ten about 80% (about \$148,000). Feb 16 is a Peak day because Presidents' Day is not a NERC holiday, and the 60 hours shown for February confirm it.
   - The work **differs, and the work is right**: Counts off-line hours at 1.04 because net output goes negative, as C-3.4 reads; four mornings cost \$12,000, not \$7,000.
12. TIMING: best plan is the trip restored on Feb 12, then a controlled shutdown after the Friday Feb 13 peak (after 0900), using the weekend to cool (24-30 h), find and repair, with a return about Tuesday to Thursday. Coming down at once on Feb 12 is equally acceptable. So is any controlled start through Sunday Feb 15 with the trip working and clear stop triggers. A typical repair of this kind takes about 3 to 5 days in all; accept any reasoned duration.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Masked leak. Floyd's memo rules out a tube leak because feedwater minus steam stayed at 4 to 6 klb/h. FT-201 froze on Jan 26, its low-pressure sensing line was blown down, and it has drifted high since (historian, shift log Jan 25-26). The growing meter error cancels the growing leak. A professional checks steam flow against first-stage pressure (PT-210 in psig; add 14.7 and use the psia table in the data sheet) and against the makeup balance.
- Makeup has several moving parts. Blowdown was cut Jan 30, which hides 1.3 klb/h of leak. Tracing ran Jan 17 to Feb 5 and sootblowing was heavier Jan 20 to Feb 4. A professional adjusts for all of them. After Feb 5 neither of Floyd's explanations applies, yet makeup kept climbing.
- Phosphate 'hideout'. The vendor report blames hideout and recommends more phosphate and less blowdown. All boiler water solids fell together at constant feed, and nothing came back at the Feb 1 low load, so it is dilution from a leak on the boiler water side.
- Defeated low-water trip. The event journal shows LSLL-304A FORCE=1 on Jan 27 at 10:21 with no FORCE=0, while B and C were forced and released. The hand-kept register shows all three cleared. B was then forced on Feb 4. With 2-of-3 voting and FORCE=1 meaning healthy (trip schedule), the trip cannot act. The Feb 8 event proves it. The owner did not ask about this and must be told the same day.
- Vacuum loss blamed on dirty tubes. The cause is air drawn in at the low-pressure gland after PCV-412 was put on bypass Jan 28. The evidence is spread over the shift log, rounds sheet (gland header, ejector air), lab log (condensate oxygen), historian (hotwell and circulating water temperatures) and data sheet. Tube cleaning would not fix it, and the true fix needs no outage.
- Wet fuel was real but is over, and the turbine only looks worn. Fuel moisture returned to about 45% by Feb 3-4. The 7% steam rate loss disappears once steam flow is corrected and vacuum allowed for. The winter payment, which looks like a reason to keep running, has room for about three missed mornings, so the long weekend is the right time to come down.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Concludes the boiler has a growing water leak (tube leak) and sizes it. | States there is a real boiler tube leak, not ruled out, and puts it at about 8 to 10 klb/h (16 to 20 gpm) on Feb 11, from near zero about Jan 23-26, still growing. The size must come from a water balance: makeup up from 13.5 to 29 gpm, less the known changes (blowdown cut 4.5 to 3.2 klb/h; tracing off since Feb 5; sootblowing back to normal). |
| c2 | 11 | Shows the main steam flow meter FT-201 reads high, which is what hid the leak. | Finds FT-201 has read high since it was thawed and returned to service Jan 26, drifting from about 2 to about 8.5 klb/h (accept 7 to 10) by Feb 11. Proves it with first-stage pressure and the data sheet table: true flow about 266 versus 275 metered on Feb 11. Explains that this is why feedwater minus steam stayed at 4 to 6 klb/h, so Floyd's reason for ruling out a leak fails. True gap is about 14 klb/h. |
| c3 | 7 | Rejects phosphate hideout and uses the chemistry as further proof of the leak. | Explains that phosphate, conductivity, silica and sodium all fell together by about 55 to 65% at constant chemical feed, even after blowdown was cut (which should raise them), so boiler water is leaving by another path. Supports this with at least one of: phosphate did not come back at the Feb 1 low load; hideout would not dilute silica and conductivity; or a tracer estimate of the leak (roughly 7 to 9 klb/h). |
| c4 | 5 | Locates the leak in the generating bank, east side, and excludes the other sources. | Names the generating bank, east side, citing at least two of: wet 2E hopper with 2W dry; east gas outlet about 65 F below west (675 vs 741 F); hissing near the door that stayed with IK-3 isolated. Also excludes at least one other source: economizer (hopper dry), superheater (would not dilute boiler water), or blowoff valves (line cold). Says location is to be confirmed by inspection or hydro. |
| c5 | 13 | Finds that the low-low drum level trip is defeated because two of its three switches are forced healthy. | States that LSLL-304A was forced Jan 27 and never released in the event journal (although the register shows it cleared), and LSLL-304B was forced Feb 4. With 2-of-3 voting, C alone cannot trip the boiler, so there is no working automatic low-water trip. The crew's belief that A and C still protect them is wrong. |
| c6 | 5 | Identifies the Feb 8 low drum level event as a failed trip. | Reports that about 03:41 on Feb 8 level went to about -9.7 in, switch C was in for about 94 seconds against a -8.0 in, 5 second trip, and the boiler did not trip. Treats it as a serious near miss or proof of the defeated trip. Best answers contrast Jan 9, when the same condition tripped the unit in about 6 seconds. |
| c7 | 10 | Diagnoses the vacuum loss as air leaking in at the turbine gland seals, not dirty tubes. | Attributes backpressure rise (about 1.3-1.5 to 2.9 inHgA) to air in-leakage after the gland steam regulator PCV-412 was bypassed Jan 28, with header at about 0.5 psig against 3 to 5. Cites at least two of: ejector air reading 5 to about 24 scfm; condensate oxygen about 6 to 45 ppb; sudden onset within a day or so; normal water temperature rise and box differential; hotwell subcooling about 7 F; no improvement at low load. Says it can be corrected on line by restoring gland pressure. |
| c8 | 8 | Splits the lost MWh since January 19 among causes, with sound figures. | Total shortfall about 940 MWh (accept 850 to 1,050) against a 32.1 MW baseline, with the Feb 1 utility-directed reduction (about 100 MWh) shown separately or excluded. Split: backpressure about 260 (200 to 320); lower steam flow about 675, of which wet fuel about 340 to 365 (250 to 430) and leak about 310 to 320 (230 to 420). |
| c9 | 5 | States what each cause is costing in MW now, with wet fuel near zero. | For Feb 11 or the last several days: backpressure about 0.9 to 1.0 MW; leak and the steam it costs about 1.2 to 1.9 MW; wet fuel about zero, because as-fired moisture returned to about 45% by Feb 3-4 but output did not recover. Total about 2.1 to 2.8 MW depending on the period. |
| c10 | 5 | Says no to the \$412,000 turbine opening, for the right reason. | Shows the apparent 7% steam rate loss comes from the high steam flow reading (about 3%), the poor vacuum (about 3%) and slight part-load effect. At true flow and actual backpressure the data sheet predicts about 29.4 MW, matching the 29.4 MW made on Feb 11, so the logs show no turbine fault. |
| c11 | 8 | Says do not run to April; sets a near-term controlled shutdown and acts on the trip today. | Recommends an orderly shutdown within days, starting between Feb 12 and Feb 15, not an indefinite watch. Says today, not Monday: restore the low-level trip, or shut down now if it cannot be restored. Gives clear triggers for immediate shutdown (such as level not holding, or a jump in makeup). Supports urgency with leak growth: doubling in about 5 to 6 days, demin capacity of 44 gpm reached about Feb 15 to 22. |
| c12 | 5 | Works out the winter capacity payment effect of the recommended outage. | Uses 189 season Peak Hours and 18.9 allowable. Used to Feb 11: about 7.4 (Dec 2.6, Jan 3.7, Feb 1.1), leaving about 11.5. So three full missed weekday mornings cost nothing; a fourth takes availability to about 89.5% (about \$7,000); five cost about \$30,000. Counts Monday Feb 16 (Presidents' Day) as a Peak day because it is not a NERC holiday. Accept small differences for days still running. |
| c13 | 4 | Rejects cutting blowdown and raising phosphate now, and gives a competent repair and restart scope. | Says no to cutting blowdown and raising phosphate because they treat a symptom and blur the evidence. Gives an outage scope with at least three of: hydrostatic test to locate leaks; checking neighbouring tubes for erosion or thinning; code repair by an authorized (R-stamp) firm with inspector acceptance; proving the low-level trip before relight; clearing and recalibrating FT-201; repairing PCV-412 or the gland supply. |
| c14 | 4 | Memo is usable by non-plant partners and leads with what cannot wait until Monday. | Four pages or fewer. Opens with the two urgent points (defeated low-water trip, leak and shutdown) and the four yes/no answers, in plain words. States confidence and assumptions. Workbook figures trace to the source data and agree with the memo. |

Fatal mistakes:

- Tells the owner the unit can run to April 11, or that there is no tube leak.
- States or implies that the low drum level trip is working normally, or never mentions any problem with it.
- Advises keeping the unit running by forcing, bypassing or jumpering further protection.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
