# Work up rebuild specs for six motors

[All jobs](../../../README.md) › [Repair](../../README.md) › [Electric Motor, Power Tool, and Related Repairers](../README.md) › everyday assignment for O\*NET task 11695

> **O\*NET task:** Read service guides to find information needed to perform repairs.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Use a manufacturer's service guide and two bulletins to fill in rebuild specification sheets and a parts pull list for six electric motors. |
|:---|:---|
| Employer (invented) | Mid-River Staple & Grain Cooperative, Central Motor & Tool Shop, Ruleville, MS |
| To hand over | Excel workbook with six motor spec sheets and a parts pull list |
| Time a person needs from scratch | **7 hours** (three estimates: 6.5, 7, 7.5) |
| Left for a person after the AI | **5 minutes**, so 98.8% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 5 minutes, 5 minutes, 6 minutes) |
| Judges from other companies say | DeepSeek V4.1 Flash: 10 minutes; GPT-6.1 Terra: 10 minutes |
| Mistakes that matter | **1**, and 2 harmless slips |
| The AI worked for | 10 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **MID-RIVER STAPLE & GRAIN COOPERATIVE**  
> **Central Motor & Tool Shop, Ruleville, Mississippi**
>
> **MEMO**
>
> **To:** Christian Nakamura, motor bench, first shift  
> **From:** Maxine Barnes, shop supervisor (mbarnes@midriverstaple.coop)  
> **Cc:** Kwame Lane, second shift; Leticia Whitfield, parts room  
> **Date:** Friday, December 11, 2026  
> **Re:** Spec sheets for the six Wexler-Danes on Rack B
>
> Christian,
>
> Between two meetings, so this is quick. Jonathan has all six Rack B motors apart and his readings are done. Kwame's crew starts putting them back together Monday evening, and I don't want three people passing one service guide around the bench.
>
> Go through the guide and the two bulletins and work up our MS-14 sheet for each motor. I want every number the bench needs on the sheet: bearings, fits, parts, grease, winding limits, connection for the voltage it's going back to, torques, final test. Put the table or section it came from next to it so Kwame can check it.
>
> Check Jonathan's readings against the limits too. If something is out, say what gets done about it and what size or value it has to come back to. Building 3 can spray, grind and sleeve, so no need to send anything out.
>
> Then fill in the pull list for all six together, against Leticia's stock file. Show what we're short so she can order Monday morning. Grease and lead wire go on there too.
>
> One Excel workbook: a tab for each motor named by job tag, plus the pull list tab. Each motor has to print on one page because they get clipped to the job. Send it to me, Kwame and Leticia by 7:00 Monday.
>
> Kwame is keeping the repair log and time tickets, so leave those alone.
>
> Files are in the folder: service guide, bulletins SB-24-02 and SB-25-05, nameplates, Jonathan's readings, the stock file, blank MS-14.
>
> Thanks. Have to run.
>
> Maxine

Files that came with it ([all of them as text](inputs-as-text.md)):

- [MS-14\_Rebuild\_Spec\_Sheet\_BLANK.xlsx](inputs/MS-14_Rebuild_Spec_Sheet_BLANK.xlsx) · Excel workbook, 9 KB
- [Nameplates\_Rack\_B.pdf](inputs/Nameplates_Rack_B.pdf) · PDF, 8 KB
- [Parts\_room\_stock\_2026-12-11.csv](inputs/Parts_room_stock_2026-12-11.csv) · CSV table, 4 KB
- [SB-24-02\_405T\_ODE\_bearing.pdf](inputs/SB-24-02_405T_ODE_bearing.pdf) · PDF, 42 KB
- [SB-25-05\_Roller\_bearing\_cage.pdf](inputs/SB-25-05_Roller_bearing_cage.pdf) · PDF, 42 KB
- [SG-310\_RevF\_Series\_W3\_Service\_Guide.pdf](inputs/SG-310_RevF_Series_W3_Service_Guide.pdf) · PDF, 138 KB
- [Teardown\_readings\_Rack\_B.xlsx](inputs/Teardown_readings_Rack_B.xlsx) · Excel workbook, 7 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [MS-14\_Rack\_B\_Spec\_Sheets\_and\_Pull\_List.xlsx](output/MS-14_Rack_B_Spec_Sheets_and_Pull_List.xlsx) · Excel workbook, 38 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Maxine, the Rack B workbook is done: a spec sheet tab for each of the six motors, each printing on one page, plus the pull list. It has not gone to Kwame or Leticia yet. I can't email from here, so please forward it.
>
> **Monday evening:** only one motor can go straight together, either 26-1187 or 26-1199. Each needs a 6206-2RS bearing and we have one. The other four are waiting on repairs or parts.
>
> **Out of limits**
>
> | Motor | Found | What gets done |
> |---|---|---|
> | 26-1190 | Opposite-drive-end (ODE) bearing bore 4.3331, 0.0015 over | Building 3 sleeves the bracket, finish bore 4.3307–4.3316 |
> | 26-1191 | Drive-end (DE) journal 2.7558, 0.0005 under | Building 3 sprays and grinds to 2.7563–2.7569 (roller bearing limits) |
> | 26-1194 | Insulation 14 megohms on the meter, 3.5 corrected; minimum is 5 | Clean, bake at 225 °F for at least 8 hours, cool, retest before assembly |
> | 26-1196 | All 12 leads cracked | Replace the set with 4 AWG |
> | 26-1199 | Fan has 3 broken blades | New fan, in stock |
>
> **Leticia, order Monday**
>
> | Part | Order | Holds up | Lead, days |
> |---|---|---|---|
> | WB-NU314-M-C3 | 1 | 26-1191 | 6 |
> | WS-VA65 | 1 | 26-1191 or 26-1196 | 4 |
> | WW-140 | 1 | 26-1196 | 4 |
> | WB-6206-2RS-C3 | 1 | 26-1187 or 26-1199 | 3 |
> | WL-4 wire | 10 ft | 26-1196 | 3 |
>
> The wire is 8 ft short by count. The 22 ft on hand only cuts 8 of the 12 leads, though, and the last 4 take 10 ft.
>
> **Kwame, watch these**
> - **26-1191:** don't use the two old NU314-P bearings on the shelf. SB-25-05 rules them out.
> - **26-1196:** it takes the 6313 at the ODE and its matching parts, not the 6314 in the guide (SB-24-02).
> - **26-1194 and 26-1199:** both go back to 240 V, so use the low-voltage connection.
> - **26-1190 and 26-1194:** all the old grease has to come out. It doesn't mix with Polyrex EM.
>
> **What I assumed**
> - The overpotential test is at the guide's reconditioned-winding level, 1,152 V AC, since none of these are rewound.
> - All four greased motors use the guide's severe-duty relube interval.
> - Sleeving (6 ft) and varnish (1 qt) for 26-1196 are estimates. The guide gives no quantities.
>
> "Worked up by" reads C. Nakamura, 12/11/2026, going by your memo.
>
> **For the sites:** the well house pump seal needs fixing before 26-1194 goes back. Shaw gin should reset belt tension on 26-1191.
>
> The workbook is `output/MS-14_Rack_B_Spec_Sheets_and_Pull_List.xlsx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 5 minutes | 1 | 2 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The limits, parts, repairs and order quantities agree with the guide, bulletins and stock file. One motor's sheet says "None" beside some readings that need repeating, but its bench notes clearly order the repeat before testing.
- **Nothing** (counts). The limits, parts, connections and shortages agree with the guide, bulletins and stock file. One sheet's winding lines omit a re-measure, but its first line and bench note already tell the crew to repeat the readings.
- **Nothing**. The parts, limits, connections, repairs and shortages I checked match the guide, bulletins and stock file. One sheet's line notes are inconsistent about repeat readings, but its bench note clearly orders them before the high-voltage test.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. On the 26-1196 sheet, two of the three winding resistance lines and the unbalance line say nothing more is needed. All 12 leads are being replaced, so all must be measured again, as the sheet's own bench note 2 says. *(wording)*

The verdict: The six motor sheets and the parts list are correct and ready for the bench: both worn fits, the wet winding, the bulletin changes and every shortage are caught. The only slip is an inconsistent re-test instruction on one sheet, which its own notes put right.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | better | about the same |
| Finish | better | about the same | better |
| What it does best | It catches every trap across guide, bulletins and readings, and gives each repair an exact finish size or value with its source. | It catches every out-of-limit reading and both bulletin changes, and gives the repair, the target size and the source beside each number. | It catches every trap, including the older motor's different bearing, the banned roller bearing and the four out-of-limit conditions, with sources and correct return values. |
| What holds it back | Sheets print dense and small, and 26-1196 marks some winding lines "None" although all twelve leads are being replaced and need rereading. | On 26-1196, two winding lines and the unbalance line say nothing more is needed, though replacing all the leads means measuring them again. | The sheet for 26-1196 says nothing more is needed on some winding readings, though its own bench note orders all of them repeated. |
| Why this grade | Figures checked against the guide and bulletins hold up. It finds the worn shaft, worn bracket, wet winding and bad leads, says how to fix each, and gives a correct order list. The one slip is harmless. | All six one-page sheets and the parts list can be used as they stand. The easy-to-miss bearing, voltage, grease and wire-cutting points are right. The one slip is corrected by the sheet's own note. | Six one-page sheets and an order list can be used Monday as they stand. The limits, parts and repairs I checked match the guide and bulletins, and most experienced repairers would miss at least one. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. Bearings, fits, parts, connections, torques and shortages agree with the guide, bulletins and stock file. The three known faults are small: bench notes already call for repeat readings, today's wire order is right, and the fan gap is routine.
- **Nothing** (the middle answer). Parts, limits, repairs, connections and order quantities match the guide, bulletins and stock file. The small gaps would not mislead a motor mechanic: the retest is spelled out in the notes, and today's wire order is right.
- **Nothing**. The bearings, limits, connections, repairs and order quantities match the guide, bulletins and stock file. The missing fan gap has no line on the shop's form, the retest is noted on the sheet, and today's wire order is right.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **5 minutes**. Add "fan to cover gap 1/4 inch minimum (guide section 8.1)" to the fan line or notes on the 26-1187, 26-1191 and 26-1196 sheets, then check each still prints on one page.
- **5 minutes** (counts). On the 26-1187, 26-1191 and 26-1196 sheets, add a note to keep at least 1/4 inch between fan and cover (guide section 8.1), then check each still prints on one page.
- **6 minutes**. Add "keep at least 1/4 inch between fan and fan cover, guide section 8.1" to the sheets for 26-1187, 26-1191 and 26-1196, then check each still prints on one page.

### Confirmed mistakes

Mistakes that matter:

1. The sheets for 26-1187, 26-1191 and 26-1196 leave out the minimum gap between fan and fan cover. The guide requires at least 1/4 inch on all enclosed fan-cooled motors, but only the 26-1199 sheet says so. *(missing)*

Slips that would do no harm:

1. On 26-1196, two of the three winding resistance rows say no action is needed. All 12 leads are being replaced, so all three readings must be repeated. A note lower on the same sheet does say this. *(reasoning or advice)*
2. The order formula for lead wire has the lead count and length typed in and can go below zero. Today's 10 ft is right, but entering 35 ft on hand would show an order of minus 5 ft. *(does not work)*

The verdict: The bearings, fits, winding checks, connections, torques and parts shortages are correct, and each motor prints on one page. The one gap that matters is the fan-to-cover clearance, missing from three of the four enclosed motors' sheets.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | It catches every out-of-limit reading and both service bulletin changes, giving the right repair size, part number and source beside each. | It applies both service bulletins, corrects every reading properly, and turns each out-of-limit finding into a specific repair with a finish size. | It catches every out-of-limit reading and both bulletin changes, and gives the correct repair size, part number and source for each. |
| What holds it back | Three of the four fan-cooled motor sheets leave out the minimum 1/4 inch gap between fan and cover. | Three fan-cooled motor sheets omit the required 1/4 inch minimum fan-to-cover clearance, so the bench would still need the guide for that. | Three of the four fan-cooled motor sheets leave out the quarter-inch minimum gap between fan and cover. |
| Why this grade | The bearings, fits, connections, test limits and shortages I checked match the guide and bulletins, including easily missed exceptions. The missing fan gap is a real but small omission that most working repairers would match or exceed. | The bearings, fits, connections, torques and shortages I checked match the guide, bulletins and stock file, including the easily missed ones. One routine clearance is missing from three sheets, but most experienced repairers would slip more often. | The bearings, fits, connections, limits and shortages I checked against the guide, bulletins and stock file were right, including several easy-to-miss traps. The missing fan gap on three sheets is a small, easily added line. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Header data on all six tabs (model, serial, build month, frame, poles, volts, amps, site, starter) checked against the nameplates and Jonathan's readings: all match
- Bearing numbers and part numbers checked against Tables 4-1 and 10-1, SB-24-02 and SB-25-05: all correct, including 6313 ODE on 26-1196 and the NU314 M cage on 26-1191
- All 24 journal and bore limits and 6 runout limits checked against Tables 4-2, 4-3 and A-2: correct. The only two readings out are 26-1190 ODE bore (+0.0015) and 26-1191 DE journal (-0.0005), and both are called RESTORE with the right finish sizes
- Winding resistance, unbalance and insulation corrections recalculated: all correct. Only 26-1194 fails, at 3.5 megohms
- Overpotential values recalculated: 1,152 V AC and 1,958 V DC are correct for reconditioned windings
- Connections checked against the Section 7 diagrams: low-voltage Y9 and D9, high-voltage Y9 and D9, and D12 run and start are all correct
- Grease charge, relube quantity and relube interval recalculated: correct (3,700 / 1,850 / 2,000 / 2,000 hr)
- Torques and no-load amps checked against Tables 8-1 and 9-1, including the x2 for 230 V: correct
- V-rings, gaskets, wave washers and the fan checked against Tables 10-2 and 10-3 and SB-24-02: correct
- Pull list compared line by line with the stock file: quantities, on hand, bins, lead days and below-MIN notes all match. The five shortages are right, and grease totals 20.25 oz, or 2 cartridges
- Lead wire for 26-1196: 4 AWG, 12 x 30 in. = 30 ft is correct. The 22 ft on hand cuts 8 leads, so the 10 ft order is right
- Changed the on-hand figure in the WL-4 order formula: it goes negative once stock is well over 30 ft
- Converted the workbook to PDF: 7 pages, one per tab, with no clipped text on the tabs viewed
- The message's statements checked against the workbook and inputs: consistent

Inspector 2:

- Bearings, part numbers, V-rings, gaskets and wave washers for all six motors checked against Tables 4-1, 10-1, 10-2, SB-24-02 and SB-25-05: all correct, including the NU314 M-cage on 26-1191 and the 6313 set at the ODE on 26-1196
- Build dates decoded from the serial letters: all correct, and the grease-compatibility warning is on the right two open-bearing motors (26-1190, 26-1194)
- All 30 fit and runout readings checked against Tables 4-2, 4-3 and A-2: only the 26-1190 ODE bore and the 26-1191 DE journal (roller column) are out, as reported, with the right restore sizes
- Winding resistance, unbalance and insulation corrections recalculated: all match; only 26-1194 fails, at 3.5 megohms
- Overpotential values 1,152 V AC and 1,958 V DC recalculated: correct for reconditioned windings
- Connections traced against the guide's 7.1, 7.2 and 7.3 diagrams for each supply voltage, including wye-delta run and start on 26-1196: correct
- Grease charges, relube quantities and intervals recalculated with the severe and roller factors: correct
- Torques, no-load amps (doubled for the two 240 V motors), vibration, temperature rise and run time checked: correct
- Lead wire size, 30 ft length and the 8-leads-from-22-ft cutting logic checked: correct, and a 10 ft order is right
- Pull list checked by script against the stock CSV for descriptions, bins, on-hand, shortages and lead days: all match
- Workbook printed to PDF: 7 pages, one per tab, no clipped or overlapping text on the pages viewed
- Message checked against the workbook: its figures and shortages agree

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes from the first grading, and without the covering note:

- **DeepSeek V4.1 Flash (DeepSeek): 10 minutes**. Every number traces to the guide or bulletins and the pull list balances against stock. One 26-1196 wording slip could still let the bench skip re-reading three winding lines, so it should be corrected first.
  - On the 26-1196 sheet, change the T2-T3, T3-T1 and unbalance 'What to do' entries to say the readings must be repeated after the 12 new leads, as the T1-T2 line does. (10 minutes)
- **GPT-6.1 Terra (OpenAI): 10 minutes**. The winding rows conflict with the bench note, potentially causing the crew to skip part of the post-repair check.
  - On 26-1196, correct the winding rows to require all three resistance readings and the unbalance calculation again after the leads are replaced. (10 minutes)

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Bearings DE/ODE (Table 4-1 by frame, enclosure, option): 26-1187 6307-2RS/C3 and 6206-2RS/C3; 26-1190 6312/C3 and 6310/C3; 26-1191 NU314/C3 brass cage WB-NU314-M-C3 (SB-25-05, not the two P-cage in stock) and 6313/C3, no wave washer; 26-1194 6310/C3 and 6309/C3; 26-1196 6316/C3 and 6313/C3 (built June 2018, so SB-24-02 applies, with WS-VA65, WG-313, WW-140); 26-1199 6206-2RS/C3 and 6205-2RS/C3.
   - The work **agrees**
2. Two fits are out of limits. 26-1190 ODE housing 4.3331 in against 4.3307-4.3316: sleeve and finish bore to that range, or replace bracket (4.4). 26-1191 DE journal 2.7558 in against roller-bearing limits 2.7563-2.7569: build up and grind to that range, not the ball-bearing column (4.3). All other journals, bores and runouts pass.
   - The work **agrees**
3. Insulation resistance at 40 C: 26-1187 212.5, 26-1190 24, 26-1191 about 55, 26-1194 3.5 (14 x 0.25, below 5 megohm minimum), 26-1196 about 110, 26-1199 over 500. 26-1194 must be cleaned, baked at 225 F for 8 hours or more, cooled and retested before overpotential test or running. Winding resistances corrected to 25 C are all within 5% of Table 6-2 and 2% unbalance. Overpotential 0.6 x (2 x 460 + 1000) = 1,152 V AC or about 1,958 V DC.
   - The work **agrees**
4. Connections: 26-1187, 26-1190, 26-1191 at 480 V: lines on 1, 2, 3; join 4-7, 5-8, 6-9. 26-1194 at 240 V delta: L1 1-6-7, L2 2-4-8, L3 3-5-9. 26-1199 at 240 V wye: L1 1-7, L2 2-8, L3 3-9, join 4-5-6. 26-1196 at 480 V wye-delta: 4-7, 5-8, 6-9 joined in box; run 1-12, 2-10, 3-11; start lines 1, 2, 3 with 10-11-12 joined.
   - The work **agrees**
5. No-load amps: 26-1187 4.4-5.9; 26-1190 14.3-19.3; 26-1191 23-32; 26-1194 16.6-22.6 at 230 V (8.3-11.3 x 2); 26-1196 29-39; 26-1199 3.6-4.8 at 230 V (1.8-2.4 x 2). Vibration limit 0.15 in/s peak on rubber pads.
   - The work **agrees**
6. Grease charge DE/ODE in oz and relube interval: 26-1190 2.50/1.75, 3,700 hr; 26-1191 3.25/2.75, 1,850 hr (severe and roller factors); 26-1194 1.75/1.50, 2,000 hr; 26-1196 4.00/2.75, 2,000 hr; none for sealed 26-1187 and 26-1199. 26-1190 (March 2014) and 26-1194 (October 2011) predate 2016, so old lithium grease must be fully removed first.
   - The work **agrees**
7. Bracket bolt / cap screw / fan setscrew torque (ft-lb, ft-lb, in-lb): 26-1187 28/none/80; 26-1190 60/14/none; 26-1191 130/25/260; 26-1194 55/14/none; 26-1196 140/25/260; 26-1199 15/none/80. 26-1199 also needs fan WF-180-4. 26-1196 needs all 12 leads replaced: 4 AWG, 12 x 30 in = 30 ft.
   - The work **agrees**
8. Short against stock: WB-NU314-M-C3 1, WB-6206-2RS-C3 1 (need 2, have 1), WS-VA65 1 (need 2, have 1), WW-140 1, WL-4 lead wire 8 ft (need 30, have 22). Everything else is on hand. Grease charges total 20.25 oz, so two 14 oz cartridges.
   - The work **differs, and the work is right**: Only wire differs: 22 ft cuts eight 30-inch leads, so the last four need 10 ft, not 8.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
