# Compare July freight options by environmental impact

[All jobs](../../../README.md) › [Office support](../../README.md) › [Shipping, Receiving, and Inventory Clerks](../README.md) › everyday assignment for O\*NET task 19834

> **O\*NET task:** Compare shipping routes or methods to determine which have the least environmental impact.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Compare the shipping methods and routes for 13 outbound utility loads, and pick the lowest-emission one that suits each load and its delivery date. |
|:---|:---|
| Employer (invented) | Northern Breaks Energy, Billings, MT |
| To hand over | Excel workbook with a one-page dock pick sheet |
| Time a person needs from scratch | **9 hours** (three estimates: 9, 9, 9) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 7 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#central-stores-shipping** · Wednesday, June 17, 2026
>
> **Kimberly Little** 9:52 AM  
> between meetings so this is quick. I need the July outbound comparison: for each of the 13 loads leaving Billings, which method and route has the least environmental impact and still works for that load and its date
>
> **Kimberly Little** 9:54 AM  
> files are in the folder. Sergio's load list, the TMS options export, Janet's method sheet (ENV-114) and carrier figures, and Logan's truck trip log
>
> **Kimberly Little** 9:55 AM  
> do it by Janet's sheet. heads up, TMS lists every option it can build and never checks it against the freight or the date, so some won't be usable
>
> **Janet Woods** 10:03 AM  
> For my July numbers I need CO2, NOx and PM2.5 on every option, including the ones you rule out (say why they're out). Then the July total for the picks against the routing guide defaults. Live formulas please, I have to be able to trace it.
>
> **Otis Watkins** 10:06 AM  
> can the picks be one page I can print and tape up at the dock. load, where it's going, how it's going, carrier, route, pickup date, due date
>
> **Kimberly Little** 10:14 AM  
> yes to both. one Excel workbook, Otis's page first, everything else behind it. where a pick isn't the routing guide default put the reason in a few words, the districts will ask
>
> **Kimberly Little** 10:15 AM  
> don't do rates, Beverly is pricing and booking off your picks starting Monday. nobody moves freight Friday July 3, it's the only holiday in July that matters
>
> **Kimberly Little** 10:16 AM  
> need it end of day tomorrow. walking into the next one

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Carrier\_emission\_figures\_2026.xlsx](inputs/Carrier_emission_figures_2026.xlsx) · Excel workbook, 7 KB
- [ENV-114\_Freight\_emissions\_comparison.pdf](inputs/ENV-114_Freight_emissions_comparison.pdf) · PDF, 5 KB
- [Fleet\_trip\_log\_2026.csv](inputs/Fleet_trip_log_2026.csv) · CSV table, 6 KB
- [July\_outbound\_loads.xlsx](inputs/July_outbound_loads.xlsx) · Excel workbook, 9 KB
- [TMS\_options\_export\_July2026.xlsx](inputs/TMS_options_export_July2026.xlsx) · Excel workbook, 13 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [July\_2026\_outbound\_comparison.xlsx](output/July_2026_outbound_comparison.xlsx) · Excel workbook, 105 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Kimberly, the July workbook is ready, with Otis's dock page first. All 13 loads have a pick that can carry the freight and makes its date. Twelve differ from the routing guide; only 26-0711 to Kalispell goes the usual way.
>
> **July total, picks against routing guide defaults**
>
> | | Defaults | Picks | Change |
> |---|---|---|---|
> | CO2 (kg) | 15,077 | 10,144 | -4,933 (-33%) |
> | NOx (g) | 29,246 | 35,451 | +6,205 (+21%) |
> | PM2.5 (g) | 433 | 733 | +301 (+70%) |
>
> **NOx and PM2.5 go up.** That comes from the three loads picked to go by rail: 26-0714, 26-0717 and 26-0720. If those three stayed on their defaults, all three measures would drop, but the CO2 saving would shrink to 2,208 kg. ENV-114 picks on CO2, so I left them on rail.
>
> **For Beverly, before booking**
> - **26-0712 and 26-0714 are tied together.** The 26-0712 truck has to finish at Great Falls and bring back the 19 retired transformers before 26-0714 is picked up July 10. If they don't come back on that truck, the 26-0712 pick reverts to the default.
> - **26-0714 is tight.** It weighs 43,200 lb against a 43,500 lb limit, and it arrives July 30 for a July 31 deadline. Please confirm the weight.
> - **26-0723 is close to the LTL limits.** It is 19,600 lb against 20,000 lb, and 22 ft against 24 ft. If it runs over either one, the pick becomes the Gallatin truckload van.
> - **The rail loads still need names.** TMS doesn't list the railroad or the far-end drayman on any of the three.
>
> The rest of the booking notes are under the totals on the second sheet.
>
> **Otis:** the dock page prints on one landscape letter sheet, in pickup order. I added a last column with the reason for each change.
>
> **Janet**
> - All 47 options show CO2, NOx and PM2.5. Nine are ruled out, each with the reason.
> - The formulas are live from the totals back to each leg and the trip log, and they reproduce your Casper example.
> - The default for 26-0712 leaves those 19 transformers in Great Falls. I added no extra trip to fetch them, so the saving may be slightly understated.
> - My other assumptions are on the "Settings & notes" sheet.
>
> Files are in output:
> - July_2026_outbound_comparison.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All 13 picks follow the company's method, carry the load and arrive on time. The dock page prints cleanly and the totals trace back. One loosely worded note about rail changes no figure, pick or booking.
- **Nothing** (counts). I recalculated the emissions for all 47 options and they match. The picks follow the method sheet, the dock page fits one sheet, and the loosely worded note about rail changes no pick or total.
- **Nothing**. Every load has a workable pick chosen by the company's own method, the figures trace back to the source files, and the dock page prints on one sheet. One loosely worded note changes no figure or booking.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The note explaining the red figures says rail is what raises NOx and PM2.5. That is true of the July total, but three shared-truck picks with no rail (26-0713, 26-0718, 26-0723) also show red increases. The figures themselves are right. *(wording)*

The verdict: All 13 picks, the emissions for all 47 options and the July totals are correct and traceable, and the dock page prints on one sheet. The only flaw is a note blaming rail alone for pollution increases that three non-rail loads also show.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | All 13 picks are correct under Janet's sheet, and live formulas trace every figure back through legs, carrier figures and trip log. | All 13 picks follow the company's method sheet correctly, with every option's emissions, rule-out reasons and totals traceable through live formulas. | All 13 picks follow Janet's method correctly, with every one of the 47 options figured in live, traceable formulas and ruled-out options explained. |
| What holds it back | The note on red figures blames rail alone, though three shared-truck picks also raise NOx or PM2.5. | The note on red figures blames rail alone, though three shared-truck picks also raise NOx or PM2.5. | The note on red figures blames rail alone, though three shared-truck picks also raise NOx or PM2.5; the back sheets print very small. |
| Why this grade | Every pick and total holds up. The dock page prints on one sheet, ruled-out options carry reasons, and booking warnings cover tight weights and the Great Falls dependency. Most experienced clerks would slip somewhere; the only fault is one loose note. | Every pick is right, including the tricky ones involving return freight, the holiday and near-ties. The dock page prints on one sheet, the totals trace back, and useful booking warnings are added. The only slip is one loosely worded note. | Every pick, date and total holds up, including the tricky return-trip, holiday and near-tie cases. The dock page prints on one sheet, and useful booking warnings are added. The only slip is one loosely worded note. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated all 47 options from the source files and the emissions, picks and totals matched. Unusable options are correctly ruled out, the dock page prints on one sheet, formulas are live, and booking risks are clearly flagged.
- **Nothing** (counts). I recalculated emissions and delivery dates for all 47 options and they match. The picks follow Janet's method, the dock page fits one sheet, and the message flags the booking risks clearly.
- **Nothing**. The picks I recalculated follow Janet's method, fit each load's limits and arrive on time. The dock page prints on one sheet, the totals trace back through live formulas, and booking risks are clearly flagged.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: All 13 shipping choices follow the company's method, and every emissions figure matched when recalculated from the source files. The dock page fits one sheet, formulas are live, and the rise in NOx and soot from rail is stated plainly. No mistakes found.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Every pick follows the method sheet correctly, with live formulas tracing each total back to individual legs and the truck log. | Every load gets the right pick under Janet's method, with live formulas tracing all 47 options back to each leg and the trip log. | Every pick follows the company's method correctly, with live formulas traceable from the July totals down to each leg and truck trip. |
| What holds it back | The supporting sheets are very wide and print tiny, and some dock-page reasons are terse or slightly technical. | The sheets behind the dock page are wide and print very small, and the dock page omits the 26-0712 and 26-0714 dependency warning. | The supporting sheets are wide and dense, so they print small, and a few dock-page reasons are terse. |
| Why this grade | All 13 picks and the totals I checked hold up, unusable options are ruled out with reasons, and the dock page prints on one sheet. It also warns about linked loads, tight limits and rising NOx and PM2.5. | All 13 choices follow the company's method and can carry the freight on time. It gives each person what they asked for, admits that two pollutants rise, and warns about tight weights and linked loads before booking. | All 13 picks hold up, the dock page prints on one sheet, and ruled-out options are explained. It also warns about rising NOx, tight weights and two linked loads, which many experienced clerks would miss. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Worked all 47 options from inputs/ in separate code (CO2, NOx, PM2.5, delivery date, capacity, handling): every figure matches the All options sheet
- Applied ENV-114 sec. 4 (lowest CO2, 5% tie, then lowest NOx): my 13 picks match the submitted 13, including the 26-0721 tie going to Prairie Lakes
- Ruled-out options: I also get nine (0711C, 0715C, 0716D, 0717C, 0717D, 0720C, 0720D, 0722E, 0723D), and the reasons given are right
- July totals: defaults 15,077 / 29,246 / 433 and picks 10,144 / 35,451 / 733 agree with mine; the rail-on-default case of -2,208 kg CO2 also agrees
- Truck mpg from the trip log: VOID lines and loaded trips home are left out correctly, and the mpg by route code matches
- Delivery dates: the July 3 holiday and weekends are skipped correctly; 26-0719 arrives Jul 8 and 26-0714 arrives Jul 30
- Copied input sheets (loads, drops, carriers, legs, trip log) compared with the originals: no differences
- Recalculated the workbook in LibreOffice: same picks and totals, and the formulas are live from the legs through to the totals
- Counted the 26-0712 trip home: the pick goes back to the Havre default, as the message and notes say
- Set 26-0723 to 20,100 lb: the pick becomes the Gallatin van (option B), as stated
- Dock page: one landscape letter page with every requested column, in pickup order, readable, and the reasons match the data
- Booking notes and message claims checked against the load sheet and carrier limits: no false statement found

Inspector 2:

- Computed CO2, NOx and PM2.5 for all 47 options from the inputs with my own code: every figure matches the All options sheet.
- Checked weight, space, piece length, handling and delivery date for every option: the same nine are out, each with a correct reason.
- Applied the lowest-CO2 rule with the 5% tie on NOx: all 13 picks match, including 26-0721, where Prairie Lakes wins the tie on NOx.
- Recomputed the July totals: defaults 15,077 / 29,246 / 433 and picks 10,144 / 35,451 / 733 both match, as do the percentages.
- Recomputed the totals with the three rail loads on their defaults: CO2 down 2,208 kg, NOx and PM2.5 also down, as stated.
- Recalculated truck mpg from the trip log: void lines and loaded trips home are excluded correctly, and all route codes match.
- Compared the copied legs, options, loads, carrier figures and trip log with the inputs: no transcription differences; drop weights and spaces read correctly too.
- Recalculated the workbook in LibreOffice: the totals hold and the formulas are live from the totals back to the legs and trip log.
- Counted the 26-0712 trip home: the pick goes back to the Havre default, as the message says.
- Raised 26-0723 above 20,000 lb, then above 24 ft: the pick becomes Gallatin option B each time, as stated.
- Checked delivery dates with July 3 and weekends skipped: 26-0719 arrives July 8 and 26-0714 arrives July 30, both as stated.
- Worked the Casper LTL example by the same method: 98.0 kg, matching ENV-114.
- Viewed the dock page: one landscape letter page, legible, in pickup order, with every field Otis asked for plus the reasons.
- Checked the booking notes and assumptions against the load sheet and carrier notes: limits, crane, totes and states served are all supported.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Picks under ENV-114 (lowest CO2 among usable, on-time options; within 5% the lowest NOx wins), pick kg CO2 vs routing guide default: 26-0711 A company flatbed via I-90/US-93 1,428.2 (is the default); 26-0712 B company flatbed finishing at Great Falls 636.2 vs 919.2; 26-0713 C LTL 268.1 vs 634.7; 26-0714 D rail carload 695.6 vs 1,873.5; 26-0715 B PCB straight truck 748.9 vs 1,243.1; 26-0716 B Gallatin van via Wyoming 911.7 vs 1,016.0; 26-0717 B intermodal 1,316.1 vs 2,204.7; 26-0718 B Bison Summit LTL 618.0 vs 731.0; 26-0719 C parcel ground 15.3 vs 171.6; 26-0720 B intermodal 1,341.7 vs 2,000.3; 26-0721 C Prairie Lakes LTL 54.9 vs 91.5; 26-0722 D contract flatbed via US-212 484.3 vs 937.4; 26-0723 C air-ride LTL 1,625.4 vs 1,825.9.
   - The work **agrees**
2. July CO2 total: picks 10,144.3 kg vs routing guide defaults 15,077.0 kg, a cut of 4,932.7 kg (32.7%).
   - The work **agrees**
3. July NOx and PM2.5 go up: NOx 35,451 g for picks vs 29,246 g for defaults; PM2.5 733.3 g vs 432.5 g. Most of the rise comes from the rail and dray legs on 26-0714 and 26-0720.
   - The work **agrees**
4. Ruled out on freight: 26-0711 C (no crane); 26-0715 C (LTL carrier does not take PCB); 26-0717 C and 26-0722 E (over the 24 linear ft LTL limit); 26-0720 C (over the 20,000 lb LTL limit); 26-0720 D (no liquids at the transload or in the boxcar); 26-0723 D (no rail, air-ride needed).
   - The work **agrees**
5. Ruled out on date, counting business days from the ready date: 26-0716 D delivers 7/30 vs 7/24; 26-0717 D 7/29 vs 7/24; 26-0720 D 8/5 vs 7/30. The carload on 26-0714 delivers 7/30, in time for 7/31.
   - The work **agrees**
6. 26-0712 B leaves out the 219-mile trip home because the truck brings back 19 retired transformers that go out on 26-0714. That gives 636.2 kg, against 919.2 kg finishing at Havre and 895.2 kg by LTL.
   - The work **agrees**
7. 26-0721: the light freight minimum applies to LTL (350 x 4 ft = 1,400 lb, not 560 lb). Bison Summit at 53.7 kg and Prairie Lakes at 54.9 kg are within 5%, so Prairie Lakes wins on NOx (128 g vs 178 g).
   - The work **agrees**
8. 26-0711: the shorter US-2 route (446 mi each way) comes to 1,553.5 kg, more than I-90/US-93 (463 mi) at 1,428.2 kg. Trip log mpg is 5.13 out and 6.84 home on US-2, 5.89 out and 7.55 home on I-90, with VOID lines skipped.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
