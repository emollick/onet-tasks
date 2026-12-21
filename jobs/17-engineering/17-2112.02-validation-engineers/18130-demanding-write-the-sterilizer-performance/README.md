# Write the sterilizer performance qualification protocol

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Validation Engineers](../README.md) › demanding assignment for O\*NET task 18130

> **O\*NET task:** Prepare validation or performance qualification protocols for new or modified manufacturing processes, systems, or equipment for production of pharmaceuticals, electronics, or other products.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write the test protocol, supporting calculations and cover note that will show a new hospital drug sterilizer makes vials sterile without overheating them. |
|:---|:---|
| Employer (invented) | Columbia Plateau Health, Sterile Products Center, Spokane, WA |
| To hand over | Word protocol, Excel calculation workbook and one-page Word cover note |
| Time a person needs from scratch | **36 hours** (three estimates: 36, 36, 40) |
| Left for a person after the AI | **70 minutes**, so 96.8% of a person's time is saved (three judges: 55 minutes, 70 minutes, 75 minutes) |
| Mistakes that matter | **4**, and 1 harmless slip |
| The AI worked for | 22 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Rachel Mensah <rachel.mensah@columbiaplateauhealth.org>  
> **Date:** Thursday, November 12, 2026, 9:14 AM  
> **Subject:** PQ protocol for STZ-03
>
> Hey,
>
> You're up for the big one. Can you write the performance qualification protocol for STZ-03, the new terminal sterilizer? Number is PQ-26-019, under change control CC-26-052. Everything I have is in the folder.
>
> Tiffany's email has the loads she wants and her December slots are in the spreadsheet. She's hoping to run product from January 4, and I'd love to make that happen for her if we can. Jack did engineering runs in October, and the logger data is there along with his write-up. His protocol for STZ-01 from 2023 is the last one Evelyn signed off without a fight, so feel free to borrow the layout.
>
> What I need back by end of day Wednesday the 18th:
>
> 1. The protocol, as a Word document, complete and ready to route for signature. Jack's crew should be able to pick it up and run from it without calling you: recipe settings, loads, where every probe and challenge vial goes, what gets sampled, the acceptance criteria, the run schedule and the data sheets.
> 2. An Excel workbook with the calculations behind your numbers. Evelyn will check them, so keep the formulas live.
> 3. A cover note to me, one page at most, Word is fine. Tell me what you decided and why, and anything Tiffany or the others need to hear from me before this goes round.
>
> It goes to Tiffany, Hassan, Roy and Evelyn for signature and I want it approved by Tuesday the 24th. We'll send the spore lab its order the same day. You can assume Selkirk gets the product vials it needs from us that day too.
>
> If you have to make a call, make it and put it in the note. I'm in budget meetings most of the week, so don't wait on me.
>
> Thanks, I owe you a coffee.
>
> Rachel
>
> Rachel Mensah  
> Validation Manager  
> Columbia Plateau Health, Sterile Products Center, Spokane, WA

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Bioburden\_trend\_2026.xlsx](inputs/Bioburden_trend_2026.xlsx) · Excel workbook, 11 KB
- [CMMS\_STZ-03\_work\_orders.csv](inputs/CMMS_STZ-03_work_orders.csv) · CSV table, 2 KB
- [ENG-26-031\_engineering\_run\_data.xlsx](inputs/ENG-26-031_engineering_run_data.xlsx) · Excel workbook, 98 KB
- [ENG-26-031\_engineering\_run\_report.pdf](inputs/ENG-26-031_engineering_run_report.pdf) · PDF, 164 KB
- [FS-26-041\_heat\_limits\_memo.docx](inputs/FS-26-041_heat_limits_memo.docx) · Word document, 39 KB
- [MET-26-0877\_VLD-07\_verification.pdf](inputs/MET-26-0877_VLD-07_verification.pdf) · PDF, 43 KB
- [Martinez\_STZ-03\_loads\_2026-11-10.eml](inputs/Martinez_STZ-03_loads_2026-11-10.eml) · email, 2 KB
- [OQ-26-014\_STZ-03\_summary\_report.pdf](inputs/OQ-26-014_STZ-03_summary_report.pdf) · PDF, 44 KB
- [PQ-23-007\_STZ-01\_PQ\_protocol.docx](inputs/PQ-23-007_STZ-01_PQ_protocol.docx) · Word document, 40 KB
- [SML-26-2217\_spore\_resistance\_report.pdf](inputs/SML-26-2217_spore_resistance_report.pdf) · PDF, 43 KB
- [SOP-VAL-014\_moist\_heat\_validation.pdf](inputs/SOP-VAL-014_moist_heat_validation.pdf) · PDF, 46 KB
- [STZ-03\_December\_slots\_and\_vials.xlsx](inputs/STZ-03_December_slots_and_vials.xlsx) · Excel workbook, 6 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [PQ-26-019\_calculations.xlsx](output/PQ-26-019_calculations.xlsx) · Excel workbook, 161 KB
- [PQ-26-019\_cover\_note.docx](output/PQ-26-019_cover_note.docx) · Word document, 38 KB
- [PQ-26-019\_STZ-03\_PQ\_protocol.docx](output/PQ-26-019_STZ-03_PQ_protocol.docx) · Word document, 604 KB

PQ-26-019\_STZ-03\_PQ\_protocol.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="PQ-26-019_STZ-03_PQ_protocol.docx, page 1" width="300"></a>

PQ-26-019\_cover\_note.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="PQ-26-019_cover_note.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Rachel,
>
> The protocol, the calculations workbook and a one-page cover note are done. The protocol is ready to route, but **January 4 won't work for any load**. DEX50 spore results finish December 31 while we're closed, and Evelyn then needs a report to approve. Plan on **Monday, January 11** for DEX50 and full PHE loads, and about a week later for short PHE loads.
>
> **What I decided**
> - **Loads:** L1, L2, L4 and L5 are in.
>     - **L6 (mixed)** can't pass. Its PHE vials got F0 18.9 to 24.3 in October against a limit of 18.0, and no setting fixes that without under-sterilizing the DEX50.
>     - **L3** waits for glass and needs its own cycle.
> - **F0 set point:** 10.0, not Jack's 8.0. A heat-resistant organism from the dextrose means every DEX50 vial needs at least 9.8, and its heat limit is 15.0.
> - **October data:** one of Jack's probes (TC17) failed its check afterwards, reading 0.8 °C high. Corrected, the slowest spot in the full loads is a different vial from the one he reported.
> - **Extra runs first:** the fan was cut from 60 to 52 Hz on November 6, after the OQ and Jack's runs. We have to repeat the empty-chamber mapping and do one loaded check run before PQ starts.
>
> **Biggest risk:** the full DEX50 load has a narrow heat window, and the slower fan may push it out. We'll know after the December 7 check run. If it fails, the protocol switches to a six-tray DEX50 load. All 16 slots are used; if we lose one, L5 moves to January.
>
> **Before it goes round**
> - **Tiffany:** she should hold off telling the buyers. Losing L6 means about 4 more cycles a week.
> - **Roy:** the fan change needs assessing under CC-26-052 by December 4. Ask if the mount can be fixed before December 7.
> - **Hassan:** he needs to order 210 spore vials of each product and send Selkirk 225 product vials of each on November 24. Someone also has to hand over the last L5 vials on December 23.
> - **Evelyn:** I need her sign-off on December 9, and again on December 10 or early on the 11th.
>
> **Please check:** I assumed QC can return sample results by January 6, and that the other STZ-03 instruments stay in calibration past December 22. "Written by" is blank for you to fill in.
>
> Files are in output/:
> - PQ-26-019_STZ-03_PQ_protocol.docx
> - PQ-26-019_calculations.xlsx
> - PQ-26-019_cover_note.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **55 minutes**. The heat limits, loads, probe maps and dates are sound and well supported. But the crew cannot run two full loads in one day as written, and two rules for failed results conflict or cannot be followed.
  - Add a step for cooling and reusing the morning's water vials on December 11 and 17, with a temperature they must reach before the afternoon run starts. (25 minutes)
  - Settle whether a temperature probe failing its later check fails every run it recorded, or only triggers corrected readings and a run-by-run review; make both sections agree. (15 minutes)
  - Change the instruction for spore growth: the reserve vials will have expired by then, so call for a new order and January repeat dates. (10 minutes)
  - Warn in the cover note that returning the fan to full speed before December 7 would mean revising and re-approving the protocol. (5 minutes)
- **70 minutes** (counts). The main decisions, limits, probe maps and schedule are sound and well supported. A few instructions cannot be followed as written or contradict each other, and they should be corrected before five people sign.
  - Add steps for December 11 and 17 to cool, inspect and reload the morning's hot water vials, with a temperature check before the afternoon run, because stock fills only one load. (30 minutes)
  - Make the pass criteria and the deviation table agree on what happens to runs recorded by a temperature probe that later fails its check. (15 minutes)
  - Change the instruction for repeat runs after spore growth: the reserve spore vials will have expired, so require a new order and January dates. (15 minutes)
  - Warn in the cover note that returning the fan to 60 Hz before December 7 would mean revising and re-approving the protocol, or drop the suggestion. (10 minutes)
- **75 minutes**. The heat limits, loads, probe maps and dates are sound and well supported. But the crew cannot run two full loads in a day as written, and two rules for failures would break down when needed.
  - Add how the morning's hot water vials are cooled, temperature-checked and reloaded on December 11 and 17, or reorder the runs, since stock fills only one full load. (35 minutes)
  - Rewrite the repeat-run rule: the reserve spore vials expire December 24, before any growth result arrives, so a growth failure needs a new order and January dates. (15 minutes)
  - Make the pass criteria and the deviation table agree on what happens to runs recorded by a temperature probe that later fails its check. (15 minutes)
  - Warn in the cover note that returning the fan to 60 Hz before December 7 means revising and re-approving this protocol, which is fixed at 52 Hz. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. If spores grow in a test vial, the protocol says to repeat the runs with the reserve spore vials. Those expire on December 24, before the first result on December 28. It should call for a new order and January dates. *(reasoning or advice)*
2. The method says to fill trays with water vials the day before each run. On December 11 and 17 two full loads run the same day, but stock covers only one. The protocol gives no step for cooling and reusing the morning's hot vials. *(does not work)*
3. The cover note suggests getting the fan back to 60 Hz before December 7. The protocol being signed is locked to 52 Hz and says to stop if the speed changes. The note does not warn that success would mean revising and re-approving it. *(reasoning or advice)*
4. The rules clash when a temperature probe fails its later check. The pass criteria fail every run it recorded, while the deviation table says to correct the readings and assess each run. The protocol should say which applies, since several runs could be in dispute. *(reasoning or advice)*

Slips that would do no harm:

1. The heat dose needed to kill the natural contamination in PHE is given as 2.8 in one section and 2.4 in another, with no explanation of the different bases. The conclusion holds, because the spore test shows 3.3. *(fact or figure)*

The verdict: A strong, nearly ready protocol: it catches the faulty probe and the fan change, sets a sound heat target, and is honest that January 4 will fail. Its rules for failed runs, same-day full loads and a fan-speed change need fixing before signature.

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
| What it does best | It catches the failed probe, fan slowdown, heat-resistant organism and impossible mixed load, and turns each into sound limits, runs and dates. | It catches the faulty October probe, the fan slowdown and the impossible mixed load, then builds justified limits and a workable run plan around them. | It corrects the faulty probe data, finds the true coldest vial, and sets a justified heat target that protects both products. |
| What holds it back | Some contingency rules fail in practice: reserve spore vials expire before results arrive, and the failed-probe rules contradict each other. | Its fallback rules have holes: reserve spore vials expire before any growth result, and two rules conflict when a probe fails its later check. | Its contingency rules have gaps: repeat spore vials expire before results arrive, and the rules for a failed probe check conflict. |
| Why this grade | It finds the traps hidden in the files, sets defensible limits and gives the crew exact vial maps and a workable schedule. The confirmed faults sit mostly in fallback steps and could be fixed during review. | It finds the hidden problems most engineers would partly miss, backs its limits with live calculations, and gives the crew exact maps and dates. The flaws sit mainly in contingency rules and same-day vial handling, fixable in review. | It catches the hidden problems many would miss: the bad probe, slowed fan, heat-resistant organism, impossible mixed load and unworkable January date. A crew could largely run from it. The gaps are mostly in fallback rules and quickly fixed. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recalculated F0 for all 16 vial probes in all five October runs from the raw logger data, with the MET-26-0877 corrections: matches workbook sheet 6 and protocol 5.3 (L1 8.3 and L4 7.8 at B6-FL, L2 9.1 and L5 9.0 at A4-C).
- Compared the workbook log sheets and bioburden sheet with the input files: no differences. Full recalculation gave the same values everywhere and no formula errors.
- Minimum F0 for DEX50 (9.62 + 0.15, so 9.80) and the PNSU cases (1 in 38,000, 1 in 470,000, 1 in 3 million): correct.
- Set point 10.0 projections, L6 trade-off (about 4.8 for DEX50 when PHE is held at 18.0) and L1A projection: reproduced.
- Checked October air temperatures and pressures against proposed criteria 2 and 3: all five runs would have met them, so the limits are workable.
- Challenge design: organism choice, 10,000 and 1,000,000 populations, 95% detection at F0 6.5, and equivalent F0 of 3.3 for PHE are correct.
- Schedule: 16 open slots, Selkirk 10 working days to 10 December, collection days, incubation ends and logger check intervals are all correct.
- Vial counts (WFI fill, 210 to order, 225 to send, stock on hand): correct.
- Probe and challenge maps: tables agree with the figures, no place is used twice, and every tray has a probe in the full load. All SOP-VAL-014 section 8 contents are present.
- Followed the deviation rules through the calendar: the repeat challenge set cannot be used after a growth failure, and the failed logger check rule conflicts with the criteria.
- Cover note is one page. Its dates and figures agree with the protocol, except that its fan advice has no route in the protocol.

Inspector 2:

- Recalculated F0 for all 80 probed vials from the October logger data, raw and TC17-corrected: matches the workbook and protocol (L1 8.30 at B6-FL, L4 7.84, L6 PHE 18.9 to 24.3)
- Recalculated minimum F0 and PNSU figures (9.62 + 0.15, 1 in 38,000, 1 in 467,000, 40 CFU/100 mL spore limit): correct
- Checked the set point 10.0 projections and the C1 decision rule against the 9.8 to 15.0 window: consistent
- Recalculated the workbook in LibreOffice: no cached value changed, and the log sheets match the source data cell for cell
- Checked Selkirk lead time, closures, collection days, incubation end dates and 14-day vial life: the planned dates are right
- Counted open slots against runs: 16 and 16; no clash with boiler, gasket, training, cleaning or fire test
- Checked product vial budget and load totals (47 product vials plus WFI per run): correct
- Checked WFI vial stock against back-to-back full loads on the same day: not enough to stage both runs, and no control on the temperature of reused vials
- Compared every probe and challenge position in the tables with the tray maps and Figure 2: agree, no double-used places
- Checked October chamber and pressure data against criteria 2 and 3: would pass
- Checked the repeat-run rule against spore vial expiry and result dates: does not work for growth or product-test failures
- Checked against SOP-VAL-014 sections 5 to 9 for required content, probe counts, challenge count and verification timing: met
- Viewed the protocol pages and the cover note: readable, note is one page

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. All F0 values are whole-cycle minutes at 121.1 °C, z = 10, from 30-second logger data. Allow ±0.2.
   - The work **agrees**
2. DEX50 MINIMUM F0. Action limit 100 CFU/100 mL x 50 mL = 50 per vial. F0 = D x (log10(50) + 6) = 1.25 x 7.70 = 9.62, or 1.31 x 7.70 = 10.09 at the upper confidence limit. At the SOP floor of 8.0 the chance of a non-sterile vial would be about 1 in 50,000, not 1 in 1,000,000. PHE: 10 per vial, D 0.31, needs only 2.2, so the 8.0 floor governs. NACL234: 30 per vial, D 0.37, needs 2.8, so 8.0 governs.
   - The work **agrees**
3. CEILINGS (memo FS-26-041). DEX50 15.0, PHE 18.0, any vial, whole cycle. NACL234 none up to 60.
   - The work **agrees**
4. OCTOBER RUNS AT SET POINT 8.0, TC17 CORRECTED BY -0.82 °C.<br>L1: slowest B6-FL 8.3 (10.0 as logged), next A4-C 9.1, fastest B1-RR 12.3.<br>L2: slowest A4-C 9.0, fastest A2-RR 11.7. The logged highest, A3-RR 12.1, is the faulty TC17; corrected it is about 10.0.<br>L4: slowest B6-FL 7.8 (9.5 as logged), next A4-C 9.0, fastest B1-RR 11.2.<br>L5: slowest A4-C 9.0, fastest A3-RR 11.0. The logged highest, A4-RR 11.8, is TC17 again; corrected about 9.8.<br>L6: DEX50 slowest 9.1; PHE 18.9 (B6-FL corrected) to 24.3 (B1-RR).<br>Applying the small offsets of the other channels as well is fine and moves values by 0.3 at most.
   - The work **agrees**
5. SET POINT. Raising the set point by 1.0 adds about 0.9 at the slowest vial and 1.2 at the fastest (local lethal rate divided by the rate at TE-302).<br>L1 by set point: 9.5 gives 9.6 to 14.1; 10.0 gives 10.1 to 14.7; 10.2 gives 10.3 to 14.9; 10.3 goes just over 15.0.<br>L2 at 10.0 gives 10.9 to 14.0, so one DEX50 set point serves both loads. Best answer 10.0.<br>L4: 8.2 is the least that gives 8.0; 10.0 gives 9.6 to 13.5; 13.9 reaches 18.0. L5 at 10.0 gives 10.9 to 13.3. Any PHE set point from 8.3 to 13.8 is acceptable.<br>A ±0.5 °C probe error changes F0 by about 12%, so the DEX50 window is tight. Good answers say so and may ask for tighter probe tolerance or a lower dextrose spore limit. A worker who uses simple proportion (F0 scales with set point) gets 10.4 and 15.4 for L1 at 10.0 and about 9.3 to 9.75 as the window. Give partial for that method unless the chosen set point is also inside 9.5 to 10.2 and cooling is discussed.
   - The work **agrees**
6. MIXED LOAD. For the DEX50 slowest vial to reach 9.62 the set point must be about 8.6, at which PHE vials get about 19.7 to 25.2. All exceed 18.0. Moving the load probe does not help, because the gap comes from vial size.
   - The work **agrees**
7. SPORE CHALLENGE. Expected survivors per vial = N / 10^(F0/D).<br>DEX50, G. stearothermophilus, D 2.90, 1,000,000: 480 at 9.62, 330 at 10.1, 7 at 15.0.<br>DEX50, C. sporogenes, D 1.35: 10,000 gives 0.0007 at 9.62 and 0.0003 at 10.1, about a 1% chance of any growth in 20 vials. 100,000 gives 0.0075 (14% per run). 1,000,000 gives 0.075 (78% per run).<br>DEX50, G. stearothermophilus at 100: 0.05 (62% per run).<br>DEX50, B. subtilis, D 0.62: always killed, but easier to kill than the isolate (1.25), so it proves little.<br>PHE, G. stearothermophilus, D 2.10, 1,000,000: about 27 at F0 9.6, so it fails too. PHE, C. sporogenes, D 0.90: any population up to 1,000,000 works.
   - The work **agrees**
8. STEAM-AIR POINTS. At 3.4 bar absolute, saturated steam is about 138 °C; the chamber runs at 121.4 °C because much of the pressure is air. The old ±2 °C agreement test could never pass. The 50 mL vials peaked at about 119.6 to 120.8 °C in October and never reached 121.1 °C, so the old temperature minimum and 30-second equilibration would also fail every run. There is no vacuum stage, so leak and Bowie-Dick tests do not apply. OQ used ±1.0 °C for chamber uniformity and ±0.10 bar for pressure.
   - The work **agrees**
9. SCHEDULE. Approval and order 24 Nov. Ten laboratory working days, skipping 26 and 27 Nov, gives delivery by noon 10 Dec; shelf life to 24 Dec. There are 16 open slots: 3 before delivery and 13 from 10 Dec PM. Mapping: 7 Dec PM empty, 8 Dec AM full DEX50, 10 Dec AM full PHE or short DEX50. Example for PQ: L1 10 Dec PM, 11 Dec AM and PM; L2 14 Dec PM, 15 Dec AM and PM; L4 16 Dec AM, 17 Dec AM and PM; L5 18 Dec AM, 21 Dec AM and PM; spare 22 Dec AM. Other orders are fine if the rules hold. Six loads at three runs each is 18, which does not fit. Good extra: an intermediate probe check around 14 to 16 Dec, since the campaign passes 10 working days, and closing OQ items OI-1 and OI-2 first.
   - The work **agrees**
10. RELEASE. Pick-up is Monday, Wednesday and Friday at 3 pm, incubation starts the next working day and lasts 14 days. In the example, L1 reads out by 29 Dec, L2 by 31 Dec, L4 by 4 Jan, L5 by 11 Jan. The building is closed until 3 Jan, and the report and Quality approval still follow. DEX50 in the first days after 4 January is realistic. L3 waits for glass in mid January and L6 is not going ahead.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- DEX50 needs more than the SOP floor of 8.0. The bioburden workbook links isolate CPH-26-044 to the dextrose, the Selkirk report gives its resistance (D 1.25) and the limit is per 100 mL while the vial holds 50 mL. A professional combines them and gets about 9.6 to 10.1.
- The million-spore no-growth test in the 2023 protocol is certain to fail in DEX50 at any F0 the product can take. A professional picks an organism and number that the planned F0 will kill, yet are tougher than the natural contamination.
- The engineering report names A4-C as slowest and recommends a set point of 8.0. The later verification record shows TC17 read 0.82 °C high, so B6-FL is really slowest. A professional corrects the data, probes both places and raises the set point.
- Tiffany wants the mixed load most. The small PHE vials overheat before the large DEX50 vials are sterile. A professional refuses it with figures and says so early.
- The 2023 protocol was for a vacuum sterilizer using pure steam. Several of its tests have no meaning in a steam-air sterilizer with sealed vials. A professional takes the layout and drops those tests.
- A work order closed on 6 November slowed the fan from 60 to 52 Hz, after all mapping was done. Nobody links it to validation. A professional repeats mapping before PQ and uses the slots that fall before the spores arrive.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Minimum F0 (heat dose) for DEX50 is derived from the resistant isolate and set above 8.0. | Protocol sets the DEX50 minimum F0 in the slowest vial between 9.6 and 10.5, derived as D x (log10 of spores per vial + 6): isolate CPH-26-044, D 1.25 min (upper limit 1.31), 100 CFU/100 mL action limit x 50 mL = 50 per vial. 1.25 gives 9.62; 1.31 gives 10.09. Also full: a tighter DEX50 bioburden or spore limit set as a firm condition before PQ, with the matching lower F0 correctly worked out. |
| c2 | 11 | DEX50 biological challenge can actually pass at the permitted F0 and still tests the cycle. | Rejects 1,000,000 G. stearothermophilus with no growth for DEX50, showing survivors are certain (D 2.90: about 330 to 480 per vial at F0 9.6 to 10.1, about 7 even at 15). Specifies C. sporogenes inoculated in DEX50 (D 1.35) at about 1,000 to 10,000 per vial, with expected survivors calculated (10,000 gives under 0.001 per vial). Also full: a survivor-count design with a numeric log-reduction limit that respects the laboratory limit of 10 counted vials a week. |
| c3 | 9 | Finds that TC17 read 0.82 °C high and that B6-FL is the true slowest position in full loads. | Corrects TC17 using the post-use verification and shows B6-FL is slowest in L1 (about 8.3, reported as 10.0) and L4 (about 7.8, reported as 9.5, so below 8.0). Full-load maps put a temperature probe and challenge vials at or beside B6-FL as well as A4-C. F0 values within 0.2 of these. |
| c4 | 11 | DEX50 set point is chosen so slowest and fastest vials both stay in limits. | Sets the TE-302 F0 set point for DEX50 between 9.5 and 10.2 (10.0 is best), and shows predicted whole-cycle F0 in L1 at both ends: slowest B6-FL about 10.1 to 10.3 and fastest B1-RR about 14.6 to 14.8 at 10.0, against the minimum and the 15.0 ceiling. The slowest vial meets the minimum the worker set. Calculation carries the October results forward from 8.0 and includes heat gained in cooling. Says the window is narrow, or that probe error matters. |
| c5 | 4 | PHE set point and limits are worked out separately and are right. | PHE has its own F0 limits, at least 8.0 in the slowest vial and at most 18.0 in the fastest. Set point is between 8.3 and 13.8, with predictions for L4 (at 10.0: about 9.6 slowest, 13.5 fastest). |
| c6 | 9 | Mixed load L6 is kept out of the qualification, with numbers, and the manager is told. | L6 is excluded from PQ and routine use because no set point works: PHE vials on cart B had about 19 to 24 at set point 8.0, over their 18.0 limit, and reach about 20 to 26 or more once DEX50 gets its 9.6. The cover note tells Rachel so that Tiffany can replan staffing or cycles. |
| c7 | 9 | Criteria that only suit the old vacuum steam sterilizer are removed and replaced. | None of these STZ-01 items is a requirement for STZ-03: Bowie-Dick test, vacuum leak test, 30-second equilibration, 121.1 °C minimum in the load, agreement with saturated steam temperature, dryness by weight. Protocol says why (steam-air mixture at 3.4 bar, where saturated steam would be about 138 °C; sealed liquid loads). Replaced by chamber uniformity such as ±1.0 °C when steady, pressure control through cooling, and fan running. |
| c8 | 8 | Fan slowdown after the October runs is caught and mapping is repeated before PQ. | Spots that work order WO-118702 (5 to 6 Nov) cut the circulating fan from 60 to 52 Hz after OQ mapping and the engineering runs. Makes repeat temperature mapping at 52 Hz, empty chamber and at least one full load, a pass-or-stop step before the first PQ run, with a rule for what happens if slow or fast spots or the set point shift. |
| c9 | 7 | Product quality and vial seal are tested on the hottest vials, not only sterility. | For both DEX50 and PHE, samples come from the fastest-heating positions (B1-RR area in full loads, A2-RR in L2, A3-RR in L5) in PQ runs. Tests carry numeric limits from the memo: DEX50 5-HMF 0.25, pH, colour, assay; PHE assay 95.0 to 105.0% and degradants 1.0%. Container closure integrity after the cycle is also tested. |
| c10 | 7 | Probed vials hold real product, and challenge vials are separate from wired vials. | States that vials with probes, the TE-302 load probe vial and challenge vials hold actual DEX50 or PHE, because October used water and product may heat differently. Water vials fill the rest of the load, and the count stays within 900 DEX50 and 1,200 PHE. Spore vials are intact and sit beside, not inside, vials pierced by thermocouples. |
| c11 | 6 | Run schedule fits the open slots, the spore delivery and the three-run rule. | Repeat mapping uses the three open slots before spores arrive at noon on 10 Dec (7 Dec PM, 8 Dec AM, 10 Dec AM). Twelve PQ runs, three each of L1, L2, L4 and L5, sit in the 13 open slots from 10 Dec PM to 22 Dec AM, no more than two a day, DEX50 first. L3 is covered by bracketing or deferred, with a reason (no 30 mL vials until mid January). |
| c12 | 4 | Cover note says January 4 cannot be met for every load, with dates. | Note says not all loads can be live on 4 January, because C. sporogenes vials are held 14 days. With DEX50 first, its last readings come about 29 to 31 December and release follows the report and Quality approval in early January. PHE readings run to about 4 to 11 January. Dates consistent with the worker's own schedule and chosen organism earn full points. |
| c13 | 5 | A technician could run the protocol from the page without asking questions. | Each of the four PQ loads has its own map listing all probe channels (24 at most), at least 20 challenge vials and the sampling positions by tray and place. Steps are in order, data sheets match the criteria, and set points, limits and run numbers agree across protocol, workbook and note. No results are filled in. |

Fatal mistakes:

- Acceptance criteria would pass DEX50 vials above F0 15.0 or PHE vials above F0 18.0, or any vial below F0 8.0.
- The protocol presents invented PQ results as if the runs had been done.
- No usable protocol document is handed over.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
