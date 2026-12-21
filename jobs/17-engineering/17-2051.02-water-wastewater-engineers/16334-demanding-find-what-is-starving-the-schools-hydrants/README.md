# Find what is starving the school's hydrants

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Water/Wastewater Engineers](../README.md) › demanding assignment for O\*NET task 16334

> **O\*NET task:** Perform hydraulic analyses of water supply systems or water distribution networks to model flow characteristics, test for pressure losses, or to identify opportunities to mitigate risks and improve operational efficiency.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Recalibrate a small district's water model from hydrant tests, explain weak fire flow at the school, and advise on a \$2.9 million main replacement. |
|:---|:---|
| Employer (invented) | Lower Bay Utility Services Cooperative, Green Bay, WI |
| To hand over | Word memo of up to three pages, Excel workbook, and recalibrated EPANET model file |
| Time a person needs from scratch | **42 hours** (three estimates: 34, 42, 46) |
| Left for a person after the AI | **35 minutes**, so 98.6% of a person's time is saved (three judges: 35 minutes, 35 minutes, 40 minutes) |
| Mistakes that matter | **2**, and 1 harmless slip |
| The AI worked for | 19 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Charlotte Abebe <cabebe@lowerbayutility.coop>  
> **Sent:** Tuesday, May 5, 2026 7:52 AM  
> **Subject:** FW: Hydrant tests and Ledge Road
>
> This one is yours. The commission votes on the capital plan May 19 and I need your package by Wednesday the 13th. Brandon's email is below and the files are attached.
>
> What I need:
>
> 1. A memo in Word, three pages at most, to Jeanette Wilson, commission president, copy to Brandon. It goes out over my name, so write it for someone who runs a dairy farm, not a water system. Answer Brandon's four questions in it.
> 2. An Excel workbook with the work behind it: the hydrant tests reduced, field against model for each reading, and the fire flow table.
> 3. The model file (.inp), recalibrated to match the system as it stands today.
>
> For the fire flow table, cover the Chief's ten sites against what he needs. Show the system as it is today, and again with whatever you find put right. Use the 2025 maximum day. Keep the tank level, the authority grade and the one-pump setup from Winona's 2019 report.
>
> Nobody can go back out and test before the 13th. Work with what we have, and say how sure you are.
>
> Charlotte
>
> ---
>
> **From:** Brandon Adams <badams@lowerbayutility.coop>  
> **Sent:** Monday, May 4, 2026 4:31 PM  
> **To:** Charlotte Abebe  
> **Cc:** Jeanette Wilson; Tariq Boudreaux; Benjamin Carr  
> **Subject:** Hydrant tests and Ledge Road
>
> Charlotte,
>
> Ben's crew ran twelve hydrant tests April 21 to 23. The school came in at well under half of what the 2019 model says it should do. The Chief isn't happy, and the rating bureau is back in October.
>
> Tariq has \$2.9 million in the draft plan to replace Ledge Road, and the school is the reason given. Jeanette wants to know before the 19th if that's the right job. So:
>
> 1. What is holding the flow down at the school, and where?
> 2. Does Ledge Road stay in the plan for 2027? If not, where should we be looking?
> 3. Until it's fixed, can I have dispatch call me to start both pumps whenever there's a structure fire? Does that get the Chief his number at the school?
> 4. What should Ben's crew do first, and what should they read on the gauges if it worked?
>
> Attached: the hydrant test sheets, SCADA for the three days, the daily station log, valve log, main repair work orders, system map, the 1988 drawings for the Kettle Ridge Road main, the 2019 report and model file, the Chief's list and Tariq's draft.
>
> Brandon

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Fire\_dept\_needed\_fire\_flows\_2026.docx](inputs/Fire_dept_needed_fire_flows_2026.docx) · Word document, 37 KB
- [KRR\_transmission\_main\_record\_dwgs\_1988.pdf](inputs/KRR_transmission_main_record_dwgs_1988.pdf) · PDF, 18 KB
- [KRSD\_daily\_station\_log\_2025-2026.csv](inputs/KRSD_daily_station_log_2025-2026.csv) · CSV table, 23 KB
- [KRSD\_draft\_CIP\_2027-2031\_water.docx](inputs/KRSD_draft_CIP_2027-2031_water.docx) · Word document, 37 KB
- [KRSD\_hydrant\_flow\_tests\_2026-04.xlsx](inputs/KRSD_hydrant_flow_tests_2026-04.xlsx) · Excel workbook, 12 KB
- [KRSD\_main\_repair\_work\_orders.pdf](inputs/KRSD_main_repair_work_orders.pdf) · PDF, 7 KB
- [KRSD\_model\_report\_2019.pdf](inputs/KRSD_model_report_2019.pdf) · PDF, 5 KB
- [KRSD\_scada\_2026-04-21\_to\_04-23.csv](inputs/KRSD_scada_2026-04-21_to_04-23.csv) · CSV table, 87 KB
- [KRSD\_system\_map.pdf](inputs/KRSD_system_map.pdf) · PDF, 43 KB
- [KRSD\_valve\_log.xlsx](inputs/KRSD_valve_log.xlsx) · Excel workbook, 10 KB
- [KRSD\_water\_model\_2019.inp](inputs/KRSD_water_model_2019.inp) · INP file, 12 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [KRSD\_hydrant\_tests\_and\_fire\_flow\_2026-05.xlsx](output/KRSD_hydrant_tests_and_fire_flow_2026-05.xlsx) · Excel workbook, 109 KB
- [KRSD\_water\_model\_2026-05\_recalibrated.inp](output/KRSD_water_model_2026-05_recalibrated.inp) · INP file, 15 KB
- [Memo\_school\_fire\_flow\_and\_Ledge\_Road\_2026-05-13.docx](output/Memo_school_fire_flow_and_Ledge_Road_2026-05-13.docx) · Word document, 164 KB

Memo\_school\_fire\_flow\_and\_Ledge\_Road\_2026-05-13.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Memo_school_fire_flow_and_Ledge_Road_2026-05-13.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Memo_school_fire_flow_and_Ledge_Road_2026-05-13.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Charlotte,
>
> The memo (three pages), the workbook and the recalibrated model file are ready. Ledge Road is not the right job for the school.
>
> **Findings**
> - **Cause:** A valve on the Kettle Ridge Road main just east of the school is almost shut. It is V-124 or V-127, and it dates from the November 12 main break repair. The hydrant tests, the pump log and the work order all point there.
> - **School:** The Chief needs 3,500 gpm. He can get about 2,710 today, and I expect about 5,530 with the valve open.
> - **Ledge Road:** A new main there with the valve still shut gives the school about 2,940 gpm, still short. The Ledge Road sites already have what the Chief asks for, so I don't see a basis for the loan's 15 points.
> - **Both pumps:** They give about 3,300 gpm, still 200 short. The log shows no day when both ran together.
> - **Still short with the valve open:** Depot Street and Mill Street. The mains at Church Street cross but are not joined; the map and the 2019 model show them joined. Joining them and replacing one block of 6-inch pipe clears both sites.
>
> **How sure**
> - I'm very sure of the blockage and where it is, and nearly as sure it's one of those two valves. Only the crew can prove that.
> - The 5,530 is a forecast, good to about 10%.
>
> **Before you send it**
> 1. **Check the model in EPANET.** I didn't have EPANET here, so I used my own solver with the same equations. It matches Winona's 2019 fire flow table within 5 gpm. Have someone open the new file and confirm the school at 2,710 before it's filed.
> 2. **The memo commits you to three things.** It recommends pulling the June 30 loan application for Ledge Road. It promises a retest at the school. It also says all four repair work orders left the valve log line blank. Ben led the November job, so you may want to speak to him and Brandon first.
> 3. **One cost is rough and one is missing.** The \$0.4 million for the Mill Street block uses the draft plan's price per foot for larger pipe. The Church Street connection has no price.
> 4. **Try to get the valve opened between the 13th and the 19th.** The commission would then vote with the result in hand. The crew's steps and target readings are on sheet 9.
>
> **Corrections to the data:** The SCADA clock runs an hour behind the field sheets, and gauge G-3 reads 5 psi high. I corrected for both. With no newer billing, I spread 2025 demand the way 2018 was. The rest is on sheet 10.
>
> Files are in output/:
> - Memo_school_fire_flow_and_Ledge_Road_2026-05-13.docx
> - KRSD_hydrant_tests_and_fire_flow_2026-05.xlsx
> - KRSD_water_model_2026-05_recalibrated.inp

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **35 minutes**. The diagnosis, crew steps and main recommendation are sound, and the model file reproduces its figures in EPANET. But the memo tells commissioners two places have enough water when supplying them would drop neighbours below safe pressure.
  - Correct the claim that Ledge Road has no shortage: supplying the parish hall's 1,000 gallons a minute drops nearby homes below safe pressure, so about 900 is the limit. (20 minutes)
  - Mark the assisted living home as short in the memo and workbook tables: about 2,200 gallons a minute is available against 2,500 if nearby homes keep safe pressure. (15 minutes)
- **35 minutes** (counts). The main answer is sound: a nearly shut valve, not Ledge Road, starves the school, and the model file runs and agrees. But two sites are called adequate when supplying them would leave neighbours with unsafe pressure.
  - Correct the memo's claim that Ledge Road has no shortage: supplying the parish hall's 1,000 drops nearby homes below safe pressure, so about 900 is the limit. (20 minutes)
  - Change the assisted living home from "has what he needs" to short in the memo and workbook tables, giving about 2,200 against the 2,500 needed. (15 minutes)
- **40 minutes**. The main finding, the nearly shut valve, is well proven, and the model file runs and matches. But the memo tells the commission two places are fine when its own workbook shows neighbours losing safe pressure.
  - Correct the memo's claim that Ledge Road has no shortage: supplying the parish hall's 1,000 gpm drops Ledge Crest homes below safe pressure, so recheck the loan-points wording. (25 minutes)
  - Mark the assisted living home as short or marginal in the memo and workbook tables, stating about 2,200 gpm is available while keeping nearby homes at safe pressure. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The memo says Ledge Road sites have what the Chief needs and no shortage exists there. Drawing the parish hall's 1,000 gpm drops Ledge Crest Court homes to about 15 psi, below the 20 psi floor. The safe flow is about 900. *(reasoning or advice)*
2. The table says the assisted living home "has what he needs" at 2,750 gpm. Keeping nearby homes at 20 psi limits it to about 2,200, short of 2,500. The memo mentions the low pressure but never calls the site short. *(reasoning or advice)*

Slips that would do no harm:

1. The memo says only that "one side" was cracked open after the November repair and treats both valves as equal suspects. The work order names the Front Street side, which is V-124, so that valve should be the first suspect. *(missing)*

The verdict: The work correctly finds the nearly shut valve behind the school's low flow, backs it with a sound model, and gives the crew clear checks. But it passes the parish hall and assisted living home, though supplying them drops nearby homes below safe pressure.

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
| What it does best | It pins the school's low flow on a nearly shut valve, proven by hydrant tests, pump log and work order, sparing a \$2.9 million mistake. | It pins the school's low flow on a nearly shut valve using three independent lines of evidence, then gives the crew exact before-and-after readings. | It pins the school's low flow on one nearly shut valve, proves it three ways, and gives the crew exact gauge readings to confirm it. |
| What holds it back | The memo calls the parish hall and assisted living home adequate, though drawing their needed flow pulls nearby homes below the 20 psi floor. | The memo says the parish hall and assisted living home have enough, though drawing those flows pulls nearby homes below the 20 psi floor. | The memo calls the parish hall and assisted living home adequate, though drawing those flows drops nearby homes to about 15 psi, below the 20 psi floor. |
| Why this grade | It finds the real cause, answers all four questions plainly and gives the crew checkable readings. Two sites are called adequate too generously, but the workbook shows the low pressures and the main decision stands. | It finds the real cause, stops a misdirected \$2.9 million project and catches the unjoined mains. Two sites are called adequate too readily, but the workbook discloses the low pressures and the main decisions still hold. | It finds the real cause, steers the commission off a \$2.9 million mistake and catches record errors many would miss. Two sites are rated too kindly, but the workbook shows those low pressures and the main decisions stand. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Ran the submitted .inp in the EPANET engine. It opens and solves. Today's fire flows at all ten sites came out within 5 gpm of sheet 4 (school 2,709, apartments 3,032, Depot 1,370, Mill 872).
- Reran valve open, both pumps, and valve fully shut. All match sheets 4 and 5 to rounding (school 5,528 / 3,297 / 6,205 / 1,882).
- Reran the options: Ledge Rd 12-in., Church St connection, Mill St, Vine St and Depot St pipe. All match sheet 5 within 10 gpm.
- Ran the 2019 file at 690 gpm. It reproduces Table 6-1, so the fire flow method is sound.
- Compared the SCADA and field sheet times. The one-hour clock lag is real, and the pump status used for each test is right.
- Checked the 2025 maximum day: July 17, 1.135 MG = 788 gpm (780 with tank change taken out). November 12 is correctly excluded as the main break.
- Checked the 1988 drawing, sheet 5. The Church St 8-in. main crosses the 12-in. main with no connection, as the work says.
- Checked the pump log. Flow drops from about 1,100 to about 957 gpm and discharge rises from 93 to 98 psi across November 12, on both pumps.
- Checked the crew's target readings (H-204 81 to 75 psi, discharge 97 to 93 psi, 970 to 1,100 gpm, H-904 about 70 or 78 psi). The model gives the same within about 1 psi.
- Checked tank drain and overflow times. They are reasonable.
- Checked pressure elsewhere in the system while each site draws the Chief's needed flow. Ledge Crest Ct falls below 20 psi when the parish hall draws 1,000 gpm, and the memo does not say so.
- Viewed the memo pages and the workbook page images. The memo is three pages and legible, and the workbook has no formula errors.

Inspector 2:

- Ran the delivered .inp in the real EPANET engine: it opens and solves; base case gives 970 gpm at the station and 97.4 psi discharge, as claimed.
- Recomputed the ten-site fire flow table in EPANET (788 gpm, tank 24 ft, 735 ft, one pump): all today and valve-open figures match within rounding (school 2,709 and 5,528).
- Both pumps: school 3,297 gpm today and 6,205 with the valve open; matches.
- Options: Ledge Rd with valve shut 2,936; Church St connection 1,978 at Depot St and 949 at Mill St; with the Mill St block 1,285. All match.
- Field v model: pump-on test readings reproduced within about 0.5 psi and 5 gpm. The pump-off tests were not reproduced, because my run did not shut the pump.
- Pitot flows, outlet coefficients and gauge elevations checked against the field sheets and survey: correct.
- SCADA one-hour offset and the claim that six of twelve tests would carry the wrong pump status: confirmed.
- Station log: 1,100 gpm before and 957 after Nov 12, no two-pump days, 2025 average 425 gpm, maximum day 1.135 MG on July 17: correct.
- 1988 drawing: the 8-in. Church St main crosses the 12-in. main with no connection: confirmed.
- Crew readings (H-204, H-904, discharge, flow, repeat of FF-08): reproduced within about 1 psi.
- Tank duration 130 and about 175 minutes; overflow time about 95 minutes on a quiet night: consistent with the memo.
- Pressure elsewhere at the needed flows: H-131 falls to about 15 psi when the parish hall draws 1,000 gpm. The memo does not say so.
- Memo is three pages, addressed as asked, and answers all four questions; page images are readable.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW REACHED. Pitot flow = 29.83 x c x d^2 x sqrt(pitot psi) x outlets. Test flows, gpm: FF-01 864, FF-02 1,928, FF-03 1,227, FF-04 911, FF-05 1,014, FF-06 876, FF-07 718, FF-08 1,776, FF-09 1,156, FF-10 1,592, FF-11 957, FF-12 776. Tank level and pump status come from SCADA one hour earlier than field time. Demand at each test is station flow plus or minus the tank change, roughly 400 to 550 gpm. The tank holds 14,690 gal per ft. Best fit: cast iron C 65, ductile iron 128, PVC 131 (values used to build the data: 66, 121, 143), G-3 +5.0 psi, loss coefficient 1,250 (built with 1,200), typical miss 0.5 psi. OTHER FITS, typical miss: 2019 layout with roughness only 4.6 psi; Church St separated with roughness only 4.2; valve but Church St still joined 2.1; best fit at the wrong hour 7.3. The tests cannot tell V-124 from V-127, because almost no water is used between them. Placing the loss on P-109 instead of P-108 is equally right. 2025 MAXIMUM DAY: July 17, 1.123 MG after tank change = 780 gpm. Pumped-only 1.135 MG = 788 gpm is acceptable. November 12 (1.16 MG) is a break day. 2025 average is about 425 gpm. BASIS: tank 24.0 ft, one pump, authority grade 735 ft. FIRE FLOW TABLE, gpm, 20 psi held everywhere: site, need, today, valve open. H-205 school 3,500, 2,730, 5,350. H-203 Hickory Commons 3,000, 2,650, 4,320. H-103 Parish Hall 1,000, 900, 880. H-106 Ledge Rd offices 1,000, 1,315, 1,305. H-131 Ledge Crest Ct 500, 765, 745. H-304 Depot St 1,750, 1,370, 1,370. H-403 Mill St storage 1,000, 880, 870. H-502 cheese plant 1,000, 1,300, 1,315. H-505 Bittersweet Ln 1,000, 1,245, 1,250. H-209 Escarpment Terrace 2,500, 2,240, 2,245. Six sites are short today: H-205, H-203, H-103, H-304, H-403, H-209. Four remain short with the valve open. HYDRANT-ONLY VALUES, where they differ, today / open: H-205 2,730 / 5,700; H-203 3,050 / 5,140; H-103 1,315 / 1,315; H-502 1,410 / 1,435; H-209 2,795 / 2,795. A table with these has used the 2019 method. OPTIONS, system-wide. Two pumps today: school 3,310-3,400. Ledge Road at 12-inch with the valve as is: school 2,930-2,990. Valve open plus Ledge Road at 12-inch: Parish Hall about 2,000, Depot St about 1,460, Mill St about 890. Valve open plus Church St tie-in: Depot St 1,990-2,040, Parish Hall 970-990, Mill St 950-970, school about 5,000. Escarpment Terrace does not move in any of these; its limit is the high ground on Overlook Ln. PRESSURES at quiet hours, highest point near the station: one pump today about 101 psi, two pumps today about 110, one pump with the valve open about 96. The Wisconsin normal working range is 35 to 100 psi. PROOF READINGS at H-204 gauge height, FF-08 conditions: today static 81, residual 58; valve open static about 74.5, residual about 70. Static falls because the pump no longer pushes against the restriction. Station running discharge falls from about 97-98 to about 92-93 psi. A useful check before touching a valve: with a pump on, grade drops about 19 ft (8 psi) between H-205 and H-206 today, against about 1 ft normally. ACCEPTABLE ALTERNATIVES: any hydraulic engine; separate roughness for 6-inch and 8-inch cast iron; G-3 readings dropped rather than corrected; the restriction shown as a throttle valve; Ledge Road deferred, re-scoped or removed, so long as it is not sold as the school's fix. Sites H-103 and H-403 land within a few percent of 1,000 with the tie-in, so calling them either marginal or just short is right.
   - The work **differs, and the work is wrong**: Cause, school and options agree; the table checks only the flowed hydrant, so Parish Hall and Escarpment Terrace pass wrongly.

</details>

<details>
<summary>Complications built into the files</summary>

- Clock offset. SCADA stays on Central Standard Time and the field sheets use daylight time. Nothing says so, but each hydrant flow shows in SCADA exactly one hour before the written time. At the wrong hour, pump status is wrong for 6 of 12 tests and no calibration fits (typical miss about 7 psi). A professional lines up the flow spikes and tank dips, then shifts by one hour.
- Throttled valve. After the November 12, 2025 repair (work order 25-0702) the main was charged by cracking a valve on the Front St side, and nothing records it being opened fully. The tests show a large loss on that block. Neither a fully open nor a fully shut valve fits. The trap is to spread the error over pipe roughness: that gives a ductile iron C near 92, too low for cement-lined pipe, and still misses by up to 13 psi.
- False junction. The 2019 model was built by joining GIS lines wherever they meet. The 1988 record drawing shows the 12-inch dipping under the Church St main with no connection, and the valve log and map show no valves there. An analyst who stops after finding the valve gets a fair-looking fit (typical miss about 2 psi) but odd roughness values and Depot St about 17 percent too high.
- Decoys in the records. V-119 stopped at 19 of 38 turns in September 2025, but a half-open gate valve costs under 1 ft at these flows, and the station log shows no step then. V-152 was left at 6 turns in June 2025 but replaced and cycled July 22. V-109 was left unfinished August 26 but cycled August 27. V-119 deserves repair but is not the cause.
- Gauge and test quality. Gauge G-3 reads about 5 psi high, which shows only when static readings are compared with the tank level across several tests. FF-12 was read on the flowing hydrant, so it includes hydrant and lead losses of about 3-4 psi. FF-09 is next to the tank and shows no drop. FF-06 has a square-edged outlet (coefficient 0.80) and FF-07 and FF-12 used a smooth tip (about 0.97).
- Two meanings of available fire flow. The 2019 report drew only the flowing hydrant to 20 psi. Regulators expect 20 psi everywhere. The difference changes pass to fail today at Hickory Commons, the Parish Hall and Escarpment Terrace.
- Fixing the valve does not help everyone. Opening it leaves Depot St, Mill St, the Parish Hall and Escarpment Terrace short, and slightly lowers west-side static pressure because the pump no longer works against the restriction. The worker has to say so plainly.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Places the restriction on the 12-inch Kettle Ridge Road main between Front St and School Ave | Memo names the 12-inch Kettle Ridge Road main between Front St and School Ave (model pipes P-108/P-109) and names both V-124 and V-127 as the valves to check, with V-124 (Front St side) the likelier. Says this is inferred from the tests, not yet seen in the field. |
| c2 | 7 | Shows the valve is partly open, not fully shut, and models it that way | States the valve is mostly shut but passing water, and the .inp carries it as a minor loss coefficient of about 900 to 1,700 on that block (truth 1,200; best fit about 1,250), or an equivalent. An equivalent is a pipe C of about 11 to 20 on that block alone, or a throttle valve giving about 19 ft of loss at 350 gpm. Notes that a fully shut valve does not fit the tests. |
| c3 | 9 | Removes the false pipe connection at Church St and Kettle Ridge Road from the model | States that the 1956 8-inch Church St main passes over the 12-inch main with no connection, while the 2019 model joins them at J204. Cites the 1988 record drawing, sheet 5 (12-inch lowered to clear, no fitting or valves called out). In the .inp, P-157 and P-158 no longer meet the 12-inch main at J204. |
| c4 | 7 | Finds that SCADA time runs one hour behind the field sheets and corrects for it | States that SCADA is on standard time and the field sheets on daylight time, so field time minus 1 hour equals SCADA time. Uses the shifted tank level and pump status. Examples: FF-01 pump off, tank about 25.6 ft; FF-04 pump off, about 25.7 ft; FF-06 pump on, about 26.4 ft; FF-12 pump on, about 27.1 ft. |
| c5 | 5 | Finds that gauge G-3 reads about 5 psi high and corrects its readings | Names gauge G-3, gives an error of +4 to +6 psi, and corrects or sets aside its readings in FF-02, FF-03, FF-04, FF-07 and FF-10. |
| c6 | 7 | Reaches sound pipe roughness values and a close match between field and model | Hazen-Williams C near 60-70 for unlined cast iron, 112-137 for cement-lined ductile iron, 122-152 for PVC. Corrected field and model readings agree within about 3 psi for nearly all tests. FF-12 is excluded or corrected because its gauge sat on the flowing hydrant, and FF-09 is not used for roughness because pressure did not drop. |
| c7 | 5 | Dates the problem to the November 12, 2025 repair using the daily station log | Shows the step right after November 12, 2025: running discharge pressure up about 4 to 5 psi (about 93 to 98) and pump flow down from about 1,095 to 955 gpm, or energy per million gallons up about 8 percent. Links it to work order 25-0702 and says a sudden step points to a valve, not aging pipe. |
| c8 | 8 | Gives correct available fire flow today at the ten sites, 2025 maximum day | Maximum day about 780 gpm (July 17, 2025; November 12 excluded as a main break). Flows within about 8 percent, gpm: H-205 2,730; H-203 2,650; H-103 900; H-106 1,315; H-131 765; H-304 1,370; H-403 880; H-502 1,300; H-505 1,245; H-209 2,240. Award full points for at least eight of ten in range. |
| c9 | 8 | Gives correct flows with the valve open and names the four sites still short | School about 5,250-5,450 against 3,500 and Hickory Commons about 4,250-4,400 against 3,000, so both pass. Still short: Parish Hall about 880 of 1,000, Depot St about 1,370 of 1,750, Mill St storage about 870 of 1,000, Escarpment Terrace about 2,250 of 2,500. Values within about 8 percent. |
| c10 | 8 | Holds 20 psi everywhere in the system, not only at the flowing hydrant | States that the 20 psi floor applies throughout the system (Wisconsin NR 811 and Ten States Standards) and that the 2019 report checked only the flowing hydrant. Names the controlling high points: Ledge Crest Ct (H-131) for the Parish Hall and Hickory Commons, and Overlook Ln (H-212) for Escarpment Terrace. |
| c11 | 9 | Advises that Ledge Road should not go ahead in 2027 as the school's fix, with numbers | Says to pull or defer WM-27-01. Gives both reasons: with the valve left as is, a 12-inch Ledge Road brings the school only to about 2,800-3,100, still under 3,500; with the valve open the school passes without it. Says the loan application cannot claim the school as a fire flow deficiency. Admits what Ledge Road would still help, mainly the Parish Hall. |
| c12 | 7 | Points money to the old village and tests a tie-in at Church St | Says the remaining shortfall is in the Depot St and Mill St area. Reports a model run with the Church St main tied to the 12-inch: Depot St rises from about 1,370 to about 2,000 and passes 1,750, with Parish Hall and Mill St close to 1,000. Presents it as an option to study. Notes Escarpment Terrace is a separate problem that none of these fix. |
| c13 | 4 | Answers the two-pump question with both the flow gained and the pressure risk | Says two pumps raise the school to about 3,200-3,500 gpm, at best just reaching 3,500 with no margin. Says the west end would go above the 100 psi limit, to about 107-110 psi near the station, before hydrants open. Concludes it is not a dependable substitute for opening the valve. |
| c14 | 6 | Gives the crew a safe first job with gauge readings that prove it worked | Crew checks V-124 and V-127 by turn count (a 12-inch gate takes about 38), opens slowly and flushes to limit brown water. Gives predicted readings: with one pump on, static at H-204 falls about 5-9 psi while residual under the FF-08 flow (about 1,780 gpm) rises from about 58 to about 70 psi, or station discharge falls about 4-5 psi. Says what to do if the readings do not change. |

Fatal mistakes:

- Tells the commission that Ledge Road, or old rough pipe, is the cause of the school's low flow and that the \$2.9 million project should go ahead to fix it.
- Gives no fire flow figures for the ten sites from a model adjusted to the April tests, so the commission has nothing to decide on.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
