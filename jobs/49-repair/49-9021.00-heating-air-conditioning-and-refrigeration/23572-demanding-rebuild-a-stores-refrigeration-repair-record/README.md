# Rebuild a store's refrigeration repair record

[All jobs](../../../README.md) › [Repair](../../README.md) › [Heating, Air Conditioning, and Refrigeration Mechanics and Installers](../README.md) › demanding assignment for O\*NET task 23572

> **O\*NET task:** Keep records of repairs and replacements made and causes of malfunctions.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Rebuild one supermarket's 2025 refrigeration repair record from scattered sources and tell the director why its low temperature compressors keep failing. |
|:---|:---|
| Employer (invented) | Sierra Loma Markets (supermarket chain), Riverside, CA |
| To hand over | Completed REF-7 Excel workbook and a Word memo of up to two pages |
| Time a person needs from scratch | **20 hours** (three estimates: 18, 20, 24) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 8 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Notes from Thursday's catch-up: Store 118 refrigeration**  
> January 15, 2026. George, Barbara, Betty, Danielle and me. Chidi called in from a roof.
>
> Hi, typing this up before I forget who said what. Most of it was general moaning about 118, and there's one real action item, which is yours.
>
> **Where we got to**
>
> - 118 (Riverside) had a rough 2025, and the paperwork is all over the place: work orders, three pocket notebooks, the cylinder log, invoices. Nobody can say what broke or why without asking a tech.
> - The low temp rack went through four compressors. Chidi thinks we're getting junk remans. Sara blamed the heat. James says it loses oil. George wants an answer he can act on.
> - George has a quote on his desk to move us to another reman supplier. Danielle has the warranty claim for the October compressor filled in except for the cause of failure. Both are waiting on you.
> - Barbara needs the leak side for her annual state refrigerant report.
> - Betty is loading the record into the CMMS. She says the import chokes on empty cells, so please put something in every box.
> - Cynthia at the store asks if she can stop throwing out ice cream. (Fair.)
>
> **Action: you, please**
>
> 1. Rebuild 118's 2025 service record on the REF-7 form, every tab. It covers both racks, CU-3, and the cases and walk-ins piped to them. Leave out the rooftop units, the ice machine and the plug-in cases.
> 2. Write George a memo, two pages at most: why the low temp rack keeps losing compressors, what those compressors cost us, what to do about the supplier quote and the warranty claim, and what we should do at the store now. He'll read it on his phone between meetings, and he knows refrigeration.
>
> **Hand over**
>
> - The filled-in REF-7 as an Excel file (.xlsx)
> - The memo as a Word file (.docx)
>
> Everything I could find is in the folder. The techs are flat out this month, so work from what's there. I'd like it by Friday the 23rd.
>
> Thanks, and sorry for the mess!
>
> Stephen
>
> Stephen Fields  
> Refrigeration Service Supervisor, Sierra Loma Markets  
> stephen.fields@sierralomamarkets.com

Files that came with it ([all of them as text](inputs-as-text.md)):

- [REF-118-02\_conversion\_sheet.pdf](inputs/REF-118-02_conversion_sheet.pdf) · PDF, 3 KB
- [REF-7\_form\_store118\_2025.xlsx](inputs/REF-7_form_store118_2025.xlsx) · Excel workbook, 12 KB
- [WO\_export\_store118\_2025.xlsx](inputs/WO_export_store118_2025.xlsx) · Excel workbook, 15 KB
- [alarm\_log\_store118\_2025.csv](inputs/alarm_log_store118_2025.csv) · CSV table, 25 KB
- [compressor\_core\_reports\_2025.pdf](inputs/compressor_core_reports_2025.pdf) · PDF, 9 KB
- [controller\_setpoints\_2025-12-30.txt](inputs/controller_setpoints_2025-12-30.txt) · text, 19 KB
- [cylinder\_log\_2025.xlsx](inputs/cylinder_log_2025.xlsx) · Excel workbook, 15 KB
- [low\_temp\_rack\_trend\_3wks.csv](inputs/low_temp_rack_trend_3wks.csv) · CSV table, 244 KB
- [meat\_coil\_backorder\_2025-08-28.eml](inputs/meat_coil_backorder_2025-08-28.eml) · email, 1 KB
- [parts\_invoices\_store118\_2025.pdf](inputs/parts_invoices_store118_2025.pdf) · PDF, 31 KB
- [rack\_names\_2025-04-17.eml](inputs/rack_names_2025-04-17.eml) · email, 1 KB
- [tech\_notebooks\_2025.docx](inputs/tech_notebooks_2025.docx) · Word document, 40 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Memo\_Store118\_low\_temp\_compressors.docx](output/Memo_Store118_low_temp_compressors.docx) · Word document, 39 KB
- [REF-7\_Store118\_2025.xlsx](output/REF-7_Store118_2025.xlsx) · Excel workbook, 31 KB

Memo\_Store118\_low\_temp\_compressors.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Memo_Store118_low_temp_compressors.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Memo_Store118_low_temp_compressors.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Stephen,
>
> The 2025 REF-7 for 118 and George's memo (two pages) are done.
>
> **This can't wait for the memo.** Six frozen case controllers (B-01, 02, 03, 04, 06, 07) were still set to R-404A on the December 30 printout. The rack has been on R-448A since April. Those cases are sending liquid back to the rack, and the #2 and #3 in there now are taking it. Changing the setting needs no parts.
>
> **What the memo tells George**
> - **Cause:** Liquid floodback killed the July, October and December compressors. December's still needs Empire's teardown, due the week of January 26. February's was a burnt contactor.
> - **Cost:** \$17,563 for the four, after core credits. \$1,200 of those credits isn't in the file yet. Labor isn't priced because there's no rate in the folder.
> - **Supplier quote:** Don't switch over this. I didn't have the quote itself.
> - **Warranty claim:** Withdraw it. Empire's terms exclude liquid damage and control faults. The cause wording for Danielle is in the memo.
>
> **For Barbara**
> - **Leak rates:**
>
> | System | Refrigerant | Leak rate |
> |---|---|---|
> | Medium temp | R-407A | 15.0% |
> | Low temp | R-404A | 10.3% |
> | Low temp | R-448A | 23.7% |
>
> - **Low temp rack:** The two figures add up to 34.0%. She should check how the state wants a rack that changed gas mid-year.
> - **Late repair:** The August liquid line leak took 16 days against CARB's 14, counting from the first leak alarm on August 3.
> - **Missing rechecks:** Three repairs have none on record: May 27, August 19 and December 10.
> - **CARB limits:** The 14-day and 45-day limits are from my own knowledge, not the folder, so she should confirm them.
>
> **For Betty**
> - Every box is filled, but a few date boxes hold words, such as "OPEN" and "Still in".
> - I added three tabs: notes, where each work order went, and cylinder backup.
>
> **For Cynthia:** Not yet. She can stop once the setting is changed and the ice cream doors and walk-in hold -12 F for 48 hours.
>
> **My calls to check**
> - The rack letters swapped on April 16, and James used the old ones into May. I sorted his jobs by refrigerant and equipment.
> - I left off store maintenance jobs such as door gaskets, hinges and lights.
> - The memo is dated January 23 and says it's from Refrigeration Service. Change either if you like.
>
> Files are in output/:
> - REF-7_Store118_2025.xlsx
> - Memo_Store118_low_temp_compressors.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The cause, costs, leak figures and dates I checked match the records, every box is filled, and the advice is sound. One weak supporting remark about the cooling injection leads to the same sensible test, so nothing changes.
- **Nothing** (counts). The cause, costs, leak figures and dates match the records, and the advice is clear and safe. One remark about the cooling injection reading zero is weak support, but the recommended check is still right.
- **Nothing**. The cause, costs, leak figures and advice match the records, and every tab is filled in. The one weak remark, about liquid injection reading zero, changes nothing because testing it is still right.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The memo backs its advice to test the liquid injection cooling by saying it read zero in all three trend weeks. It was not installed in March, and later temperatures never reached its 225 F switch-on point, so zero was normal. The test is still sensible. *(reasoning or advice)*

The verdict: The work correctly traces the compressor failures to six case controllers left on the old refrigerant setting, and its costs, leak records and advice match the files. The only flaw is a weak reason given for one sensible check.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | better | about the same |
| What it does best | It traces three compressor failures to case controllers left on the old refrigerant setting, and proves it with trend data, teardowns and a technician's own readings. | It traces three compressor failures to six case controllers left on the old refrigerant setting, and proves it with trend data, teardowns and a field reading. | It traces three compressor failures to case controllers left on the old refrigerant setting, and proves it with trends, teardowns and a technician's own readings. |
| What holds it back | The memo is dense for phone reading, and it treats a normal zero reading on the liquid injection as a warning sign. | The memo is dense for phone reading, and it treats normal zero liquid injection readings as a reason for concern. | The memo is dense for reading on a phone, and it treats a normal zero reading on the liquid injection as grounds for concern. |
| Why this grade | It finds the real cause that everyone on site missed, gets the costs and leak figures right, and gives clear decisions on the quote and claim. The service record is complete and traceable. Only a harmless slip was found. | It finds the real cause, gives George clear answers on cost, quote and warranty, and flags the urgent no-parts fix. The service record is complete and cross-checked. Most experienced mechanics would miss or muddle some of this. | It finds the real cause everyone at the company missed, gets costs, leak rates and swapped rack names right, and gives George clear decisions. Most experienced people would miss something here; its only slip is harmless. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Costs: the four replacement compressors with tax, less \$600 core each, come to \$17,563.12. The three floodback losses come to \$13,278.37. Both match the memo. Labor of 66.5 h and the two core credits still missing also check out.
- Root cause: the 12/30 setpoint report shows CC-B01, 02, 03, 04, 06 and 07 on R404A and CC-B05 on R448A, as stated.
- Trend file recalculated (coil outlet minus rack SST): six cases average about -3.8 F and are below zero in every non-defrost reading in September and December. B-05 runs +7.9 F, and all seven ran +7.9 F in March. Matches.
- Return gas (11 F to -10 F) and sump temperatures (about 110 F to about 60 F) match the trend file.
- Alarm log: 40 low temp oil level trips after the conversion, all on compressors 2 and 3. Matches.
- Run days of 84, 161 and 170, and 111 for today's #2, recalculated correctly.
- Teardown findings, serials, dates in and out, and warranty exclusions match the core reports and invoices.
- Refrigerant pounds rebuilt from cylinder weights: 172, 80.5, 179 and 38 lb. Leak rates of 15.0, 10.3, 23.7 and 82.6% are correct. Winter charge, conversion charge, trim and put-back gas are handled correctly.
- Rack letter swap: the May work orders written under the old names are assigned to the right rack.
- Service record: 26 lines traced to work orders and notebooks. All 98 work orders are accounted for, and causes, parts and dates agree with the sources.
- Leak log: 10 leaks, with days to repair, the late August repair, the meat coil parts delay and the missing rechecks all correct.
- Form: no empty cells in the import tabs, column headings unchanged, every tab filled.
- Memo: two pages, readable, and answers every question in the brief. The message agrees with the files.

Inspector 2:

- Refrigerant pounds rebuilt from cylinder weights: R-407A 172 lb, R-404A rack 80.5 lb, R-448A 179 lb, CU-3 38 lb. Leak rates 15.0%, 10.3%, 23.7% and 82.6% all match the form.
- Other lb in and out (winter charge, conversion recovery 761.5, initial 735, trim 20, recovered and put back): all match.
- Compressor costs rebuilt from the Empire invoices and credits: 4,284.75 + 4,366.31 + 4,366.31 + 4,545.75 = 17,563.12, floodback share 13,278. Match. The two missing \$600 core credits are confirmed.
- Labor 66.5 h, service days 84 to 170, and today's #2 at 111 days: all match.
- Trend file: six cases average about -3.8 F true superheat and never go above zero outside defrost in September and December. B-05 holds about +8 F, and all seven held about +8 F in March. Matches the memo.
- Return gas, sump temperatures, 12.5 psig suction and dew points: match the trend file and refrigerant properties.
- Alarm log: 40 oil trips from 04/19 to 12/29 on #2 and #3. Found dates for the leaks, fan 3, compressor 1 and B-05 agree.
- Setpoint printout: B-01, 02, 03, 04, 06 and 07 on R-404A, B-05 on R-448A. Matches.
- Teardown findings, serials, and dates in and out checked against the core reports and invoices: correct.
- Rack letter swap: James Warren's May jobs are assigned to the right rack by refrigerant.
- All 98 work orders are accounted for on the check tab. Ones sampled against the service record agree.
- Leak log days, 14 and 45 day calls, test results and missing rechecks: all correct.
- Form headers are unchanged, with no empty cells in the data tabs. The memo is two pages and readable, and the Service record and Leak log print clean.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. ROOT CAUSE. The low temp rack (REF-118-02) was converted from R-404A to R-448A on 4/14-4/16/2025. The contractor changed the suction group and condenser. Nobody changed the case controllers, whose settings date from November 2022. At 12.5 psig a controller on R-404A thinks the gas boils at about -26 F and holds the coil outlet at about -18 F to show 8 F. The real R-448A dew point is about -15 F (published charts give roughly -13 to -16), so liquid leaves the coil. Trend averages: superheat of the gas returning to the rack fell from about 32 F in March to about 4 F in September and December (near zero after defrosts); compressor discharge temperature fell from about 199 F to 155 F and 143 F, when R-448A should run hotter than R-404A; crankcase temperature fell from about 112 F to 66 F and 58 F. Liquid injection stayed at 0%, so it is not the source. There was one oil level alarm before conversion (the 2/12 start-up) and dozens from 4/19 on.
   - The work **agrees**
2. COMPRESSORS. #2, 2/11: contactor lost a pole, two phases burnt (E1), confirmed. #3, 7/9: floodback, confirmed. #2, 10/3: floodback, confirmed. #3, 12/18: floodback probable, not confirmed. Compressors #1 (09D27714L) and #4 (16B11840L) ran all year, as did the four medium temp compressors. Medium temp #1 was repaired in place with a valve plate on 7/14. Prices before tax: 3,940 + 4,015 + 4,015 + 4,180 = 16,150. Core deposits of \$600 each were credited for the first two; no credit is on file for the last two (\$1,200). Labor is not priced in the files. A worker who adds related parts is fine if the compressor figure can still be seen.
   - The work **agrees**
3. LEAK LOG (found, repaired, days, pounds, follow-up). Low temp: king valve 1/17, 1/21, 4, 47.0, 1/28. Circuit 06 flare 3/18, 3/18, 0, 33.5, 3/25. Liquid line 5/13, 5/20, 7, 42.0, 5/27. Liquid line 8/3, 8/19, 16, 66.5, none on record. B-04 flare 9/30, 9/30, 0, 12.5, 10/7. Liquid line 11/5, 11/12, 7, 58.0, 11/19. Medium temp: dairy 3 coil 2/19, 2/24, 5, 38.5, 3/3. Valve core 5/27, 5/27, 0, 24.5, none on record. Meat coil 8/27, 9/18, 22, 30.0 + 61.0, 9/25. Relief valve 12/9, 12/10, 1, 18.0, none on record. All ten have a test on the day of repair. Pounds come from the weighed cylinder log, not the rough figures in work orders (for example 'about 75' was 66.5).
   - The work **agrees**
4. RULES A MARKER NEEDS. California's Refrigerant Management Program covers systems over 50 lb. Any leak must be fixed within 14 days of first detection, or 45 days if a needed part is documented as unavailable. A test is needed at repair and again once the system is back to normal running. Leak rate is pounds added in the year to replace leaked gas divided by full charge. The federal 20% and 30-day leak rule did not apply to these HFC refrigerants in 2025; a federal HFC leak rule for systems of 15 lb and up starts 1/1/2026. Mentioning the 2026 rule is a plus but is not required.
   - The work **agrees**
5. REFRIGERANT NOT COUNTED. Medium temp: 55.0 in on 1/9 and out on 5/6; 9.0 out and back on 7/14. Low temp: 11.0 out and back on 2/12; 761.5 recovered at conversion; 735.0 + 20.0 new charge; 10.0 out and back on 7/10. CU-3 (46 lb) is under 50 lb, so it stays off the leak log: 9.5 + 14.0 + 12.0 + 2.5 = 38.0 lb, 82.6% if calculated.
   - The work **agrees**
6. MALFUNCTIONS (25; 27 if the liquid line is three lines). (1) 1/17-1/21 low temp rack, receiver king valve packing leak (S1), 47.0 lb; (2) 1/30 medium temp, dairy walk-in evaporator fan motor, bearings worn out (M1); (3) 2/11-2/12 low temp compressor #2 motor burnt, contactor pole burnt off (E1); (4) 2/19-2/24 medium temp, dairy case 3 coil leak, fan shroud rubbed through the bend (M2), 38.5 lb; (5) 2/27-10/6 CU-3 repeated low charge, condenser coil corroded (K1), four visits, 38.0 lb; (6) 3/4-3/6 low temp circuit 03 defrost heater open; (7) 3/18 low temp circuit 06 flare leak, badly made flare (W1), 33.5 lb; (8) 3/27 medium temp wet rack produce, valve strainer plugged (R3); (9) 4/19 or 4/24 through 12/29, low temp oil level failures on #2 and #3, about 9 gal of oil added (effect of floodback, C1 or R1); (10) 5/13-11/12 low temp liquid line leak at the 4th hanger, three repairs (M2 or W1), 42.0 + 66.5 + 58.0 lb; (11) 5/27 medium temp suction header access valve core leak (S1), 24.5 lb; (12) 6/17 low temp B-05 case controller board drowned by a backed-up drain (C2); (13) 7/2-7/14 medium temp condenser fan 3 motor failed, coil dirty; (14) 7/14 medium temp compressor #1 valve plate burnt by high head and discharge temperature (R2); (15) 7/9-7/10 low temp compressor #3 (R1 or C1); (16) 8/5 medium temp dairy EPR pilot stuck, grit (R3); (17) 8/21 low temp B-03 transducer changed, part was not faulty (C1); (18) 8/27-9/18 medium temp service meat coil, corroded by vinegar cleaner (K1), 91.0 lb; (19) 9/30 low temp B-04 flare nut cracked, overtightened (W1), 12.5 lb; (20) 10/3-10/4 low temp compressor #2 (R1 or C1); (21) 10/21-10/23 low temp B-02 defrost termination sensor, nicked wet wire (C2); (22) 11/18 medium temp condenser fan 1 contactor (E1); (23) 12/9-12/10 medium temp receiver relief valve weeping, 18.0 lb; (24) 12/18-12/19 low temp compressor #3, not yet confirmed; (25) 12/22 low temp walk-in freezer B-08 fan motor (M1). Reasonable differences in code are fine where the plain-words cause is right. The winter charge, the conversion and the inspections are not malfunctions.
   - The work **differs, and the work is right**: 26 lines: liquid line split into three, and the needless transducer swap folded into the floodback line it belongs to.

</details>

<details>
<summary>Complications built into the files</summary>

- False superheat reading. The setpoint printout shows six freezer case controllers still on R-404A while the rack is on R-448A. The trend file shows them at a perfect-looking 8 F. A professional knows R-448A has a dew point about 12 F higher at the same pressure (about -15 F against -26 F at 12.5 psig), so a coil outlet at -18 F is still wet. B-05, set up fresh in June, shows what the others should look like. Sara's 8/21 gauge reading says the same thing and she dismissed it.
- Four failures that look like one. The shop codes three of them 'motor grounded'. The February burn (two phases burnt, one clean, good bearings) is a lost phase. The July and October ones (motor-end bearings wiped, rotor drag, one burnt spot) are liquid floodback in a suction-cooled compressor. The December one has not been opened, so its cause is only probable.
- Rack letters swapped on 4/16/2025, stated only in the controls contractor's email. James was not copied and used the old letters into late May in work orders and the cylinder log. Refrigerant type, case names and serials settle which machine is meant.
- What counts as leaked gas. The cylinder log mixes leak top-offs with the conversion charge, a 20 lb trim charge (the notebook shows the full charge became 755 lb, not the 735 on the conversion sheet), a winter charge added in January and removed in May, and gas recovered and put back. Only leak top-offs go in the rate.
- The August leak looks like a 5-day repair on the work order. The alarm log shows the same zone alarming from 8/3, so it took 16 days. The meat coil looks late at 22 days but the back-order email supports the extension.
- Three leak repairs have no follow-up test, and the brief asks for something in every box. The honest entry is 'no record'. Likewise three 'bad braze' leaks are really one rubbing fault, explained only in James's 11/12 note.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 14 | Names the wrong refrigerant setting in the freezer case controllers as the root cause. | Says the low temp rack was converted to R-448A in April 2025 but six case controllers (B-01, B-02, B-03, B-04, B-06, B-07) are still set to R-404A, so their valves overfeed and liquid returns to the compressors. Says the 8 F superheat they display is false: true superheat is zero or below. Only B-05 is set correctly. |
| c2 | 8 | Records the July and October compressor failures as liquid floodback, not motor, heat or defect. | Both lines (#3 on 7/9 and #2 on 10/3) give floodback or the controller setting as the cause (code R1 or C1), and the record or memo cites the inspection evidence: bearings worn worst at the motor end, rotor dragging, one burnt spot, clean valves. |
| c3 | 8 | Separates the February compressor failure and blames the burnt contactor. | The 2/11 failure of #2 is put down to loss of one phase from a burnt contactor pole (code E1). Evidence: two phases burnt evenly, the third clean, bearings good, and James's note that one pole was burnt off. Memo or record says it is not part of the later pattern. |
| c4 | 7 | Marks the December compressor failure as not confirmed. | The 12/18 failure of #3 has Confirmed = N, calls floodback probable (or code U1 with floodback suspected), and says the inspection is still to come, scheduled for the week of 1/26/2026. |
| c5 | 7 | Memo answers all three technician theories with evidence from the files. | Heat: high head alarms in July were on the medium temp rack, and the low temp failures also came in October and December. Junk remans: the July failure was a 2009 original, and the October unit's build sheet was in tolerance. Oil loss: oil trips began 4/19, three days after conversion, and about 9 gal was added with no leak, so oil was being diluted or carried off by liquid. Any sound evidence is fine. |
| c6 | 8 | Advises against a defect claim and against changing supplier to fix this. | Says not to send the October claim as a defective part, because the cause is liquid floodback and the Empire invoice terms exclude it. Says changing supplier will not stop the failures, so the quote should not be taken for this reason. |
| c7 | 7 | Puts correcting and proving the controller setting first among the store actions. | First action, to be done at once: set the six controllers to R-448A. Then check true superheat at the cases with gauges and a pipe thermometer, and check the gas returning to the rack (about 20 F superheat or more at the compressor). Also checks the compressors now running, since #3 tripped on oil again on 12/29. |
| c8 | 12 | Gives the right pounds added and leak rate for both racks. | REF-118-01, R-407A: 172.0 lb on 1,150 = 15.0%. REF-118-02, R-404A: 80.5 lb on 780 = 10.3%. REF-118-02, R-448A: 179.0 lb on 755 = 23.7%. Rates within 0.2 points. A combined low temp figure (about 34%) may be shown as well. Initial charge (735 + 20 trim), the 55 lb winter charge and gas put back are not counted as leaks. |
| c9 | 4 | Memo can be acted on from a phone in a couple of minutes. | Two pages or less. The cause and the decisions on the claim, quote and controllers are in the opening lines. Plain sentences, short sections, no wide tables, and nothing in it contradicts the workbook. |
| c10 | 7 | Judges the August and September leak repairs correctly against California's 14-day rule. | Liquid line leak repaired 8/19: found 8/3 (first zone 2 alarm), 16 days, late. Meat coil leak: found 8/27, repaired 9/18, 22 days, acceptable because the part was unavailable and the supplier email proves it (45-day allowance). All other rack leaks are shown as within 14 days. |
| c11 | 5 | States that three leak repairs have no follow-up test on record. | The 5/27 valve core, 8/19 liquid line and 12/10 relief valve say 'no record' or similar in the follow-up box, with no invented date, and Stephen, Barbara or George is told. Noting that the 6/19 or 9/16 leak inspection found nothing is fine if it is labelled as that. |
| c12 | 5 | Links the three liquid line leaks as one recurring fault with its real cause. | The repairs of 5/20, 8/19 and 11/12 are tied together as the same spot at the 4th hanger. Cause given as the pipe rubbing on a bare strut clamp after the cushions were left out at the April conversion, not bad brazing. One line or three cross-referenced lines are both fine. |
| c13 | 5 | Service record holds all the malfunctions, each on the right machine. | At least 22 of the 25 malfunctions listed in 'answers', repeat visits grouped, no PMs, rooftop units or plug-in cases. Rack letters swapped on 4/16 are handled: 2/11 'Rack A', 5/2 'Rack A' and 5/20 'Rack A' are REF-118-02; 5/6 and 5/27 'Rack B' are REF-118-01. |
| c14 | 3 | Gives the right compressor serial history and compressor cost. | #2: 11F60382L out 2/12, RX-24-88150 in 2/12 and out 10/4, RX-25-13902 in. #3: 09D27719L out 7/10, RX-25-10477 in and out 12/19, RX-25-16231 in. Cost: four compressors \$16,150 before tax (\$17,563 with tax), of which the last three are \$12,210 (\$13,278). Core deposits shown separately or noted. A day's difference between failure and change-out dates is fine. |

Fatal mistakes:

- The memo tells George the compressors are defective, or that changing supplier will fix the problem.
- Test dates, inspection results or causes are made up to fill empty boxes.
- The workbook or the memo is missing or will not open.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
