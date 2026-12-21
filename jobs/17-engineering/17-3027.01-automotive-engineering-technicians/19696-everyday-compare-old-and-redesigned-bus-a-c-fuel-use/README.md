# Compare old and redesigned bus A/C fuel use

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Automotive Engineering Technicians](../README.md) › everyday assignment for O\*NET task 19696

> **O\*NET task:** Analyze performance of vehicles or components that have been redesigned to increase fuel efficiency, such as camless or dual-clutch engines or alternative types of air-conditioning systems.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out from bench data how much fuel a redesigned shuttle-bus air conditioner saves one transit fleet, and whether it cools as well, then report it to the customer. |
|:---|:---|
| Employer (invented) | Park River Climate Products, Inc., Hartford, CT |
| To hand over | Word test report and Excel calculation workbook |
| Time a person needs from scratch | **16 hours** (three estimates: 14, 16, 16) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 9 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Kathleen Hollis <khollis@parkriverclimate.com>  
> **To:** Brandon Watkins <bwatkins@parkriverclimate.com>  
> **Date:** Tuesday, October 13, 2026, 8:12 AM  
> **Subject:** Fwd: Will the new A/C unit save us fuel?
>
> Good morning Brandon,
>
> Otis's note is below, and it's a fair question. Marisol and Thomas have finished both bench series, so we can give him a real answer. Could you work up the PR-45C to PR-45V comparison for his buses and write it up as TR-26-031?
>
> I need two things by Friday: the test report in Word, addressed to Otis, and the calculation workbook in Excel. TP-114 covers the method and what goes in the report. Otis knows buses inside out but he isn't a lab person, so please write it with him in mind.
>
> Attached are the procedure, the run log, both bench exports, the engine fuel map and the A/C hours Otis sent us.
>
> Thank you for taking this on. I know it's been a full month.
>
> Kathleen
>
> ---------- Forwarded message ----------  
> **From:** Otis Hart, Fleet Maintenance Manager, Scantic Valley Transit  
> **To:** Kathleen Hollis  
> **Date:** Monday, October 12, 2026, 3:47 PM  
> **Subject:** Will the new A/C unit save us fuel?
>
> Hi Kathleen,
>
> It was good to see you and Diane at the garage last week. Diane's flyer says the new PR-45V cuts the fuel the A/C uses by about a third. Is that true for the way we run? I'd like to know what it comes to in gallons and dollars for a season, per bus and for all 14. We're paying \$3.06 a gallon.
>
> My other question is cooling. Our buses sit at the dialysis center with the engine idling and the door open, and on a hot afternoon that's when I hear about it. Will the new unit keep up as well as what we have now?
>
> I sent our A/C hours for this summer separately. I see my board on the 22nd and would love to have this in hand.
>
> Thanks so much,  
> Otis

Files that came with it ([all of them as text](inputs-as-text.md)):

- [EM-073-02\_fuel\_map.xlsx](inputs/EM-073-02_fuel_map.xlsx) · Excel workbook, 7 KB
- [PR-45C\_bench\_export\_2026-06.csv](inputs/PR-45C_bench_export_2026-06.csv) · CSV table, 95 KB
- [PR-45V\_bench\_export\_2026-09.csv](inputs/PR-45V_bench_export_2026-09.csv) · CSV table, 98 KB
- [SVT\_AC\_hours\_2026.xlsx](inputs/SVT_AC_hours_2026.xlsx) · Excel workbook, 14 KB
- [TP-114\_RevD.pdf](inputs/TP-114_RevD.pdf) · PDF, 46 KB
- [TR-26-031\_run\_log.xlsx](inputs/TR-26-031_run_log.xlsx) · Excel workbook, 8 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [TR-26-031\_calculation\_workbook.xlsx](output/TR-26-031_calculation_workbook.xlsx) · Excel workbook, 587 KB
- [TR-26-031\_test\_report.docx](output/TR-26-031_test_report.docx) · Word document, 103 KB

TR-26-031\_test\_report.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="TR-26-031_test_report.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="TR-26-031_test_report.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Kathleen,
>
> The report to Otis (three pages, Word) and the calculation workbook (Excel) for TR-26-031 are ready for your review.
>
> **What it tells Otis**
> - **Fuel:** On his hours, the PR-45V saves about a quarter of the A/C fuel (24.5%), not a third. That is about 980 gallons and \$3,000 a season for the 14 buses, or about 70 gallons and \$215 per bus.
> - **Cooling at idle:** It doesn't quite keep up. The PR-45V made 3 to 5% less cooling at every idle point. At the 110 °F hot idle point it made 2.6% less, with discharge air 0.8 °F warmer. It won't fix his dialysis center complaints, and the report says so.
> - **Cooling on the move:** It is the same at 75 and 85 °F, and 4 to 6% better at 95 °F.
>
> **Before it goes out**
> 1. **Diane's flyer:** No test point reached a third; the best was 30%, at idle on a 75 °F day. I haven't seen the flyer, only Otis's description. She should know before his board meets on the 22nd.
> 2. **Higher idle and closed door:** I told Otis these should help his stops more than a new unit would. That is my judgment from how cooling rises with compressor speed, and the report says we haven't tested either. Please strike it if you'd rather not say it.
> 3. **Approval:** I dated the report October 16 and left your approval line blank.
>
> **Judgment calls**
> - I used Otis's hours as sent. Bus 413 started June 1 and bus 406 was in the body shop for most of July. Full seasons for both would add about 23 gallons to the fleet saving.
> - Run V03 is void and excluded; the rerun is used. The U-85 repeats and heat balances are within TP-114 limits.
> - An outlet thermocouple was open from the second PR-45C run on. The heat balances show no sign that it shifted the results, and the report mentions it.
> - TP-114 leaves blower heat out of capacity. If all of it ends up in the cabin air, the hot idle gap shrinks from 2.6% to about 1.2%. I kept that out of the report because it is outside the procedure; it is on the workbook's Sensitivity sheet.
>
> Brandon
>
> Files are in output/:
> - TR-26-031_test_report.docx
> - TR-26-031_calculation_workbook.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | nothing | 0 | 3 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Recalculating from the raw test data gave the same fuel, dollar and cooling figures. Both of Otis's questions get plain, honest answers. The known slips in wording would not change his decision or what he tells his board.
- **Nothing** (counts). Both of Otis's questions are answered plainly and correctly: about a quarter less fuel, with slightly weaker cooling at idle. Gallons and dollars trace to the test data. The three confirmed slips change no decision.
- **Nothing**. Fuel, dollar and cooling figures trace back to the test data and follow the company's procedure. Both customer questions get plain, correct answers. The known slips are small and would not change what he tells his board.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The report says the new unit's air is 0.8 °F warmer at 110 °F idle without saying this is measured before the blowers add heat. Air reaching passengers would differ by about 0.4 °F, and the idle cooling gap is 1 to 4%, not 3 to 5%. *(missing)*
2. The report lists each temperature band's share of hours and its saving, then says they combine to 24.5%. Those numbers combine to 25.4%. The 24.5% is correct, but comes from weighting by fuel used, not hours. *(reasoning or advice)*
3. The report says an outlet air sensor failed after the first run of the old unit and was left out from then on. The run log records it as failed and left out only from the fourth run. *(fact or figure)*

The verdict: The fuel, dollar and test figures are correct, and both of the customer's questions get clear, honest answers. The flaws are small: one explanation of the 24.5% does not add up, and the idle cooling gap is somewhat overstated for air reaching passengers.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | better | better |
| What it does best | It answers both of Otis's questions in plain words up front, with correct gallons, dollars and idle cooling traced through live workbook formulas. | It answers both of the fleet manager's questions up front, correctly and honestly, with gallons and dollars traceable through live formulas to the bench data. | Opens with a correct, plain answer on fuel, dollars and idle cooling, backed by a live workbook that traces every figure to the bench data. |
| What holds it back | The weather-band shares and savings do not combine to the stated 24.5%, and blower heat is left out of the idle air comparison. | Small explanatory slips, such as temperature-band shares that do not combine to 24.5% as stated and the wrong timing for the failed sensor. | It leaves blower heat out of the idle cooling comparison, though its own workbook shows this makes the new unit look slightly worse than passengers would feel. |
| Why this grade | The savings figure is right, corrects the sales flyer's one-third claim, and says frankly that idle cooling will not improve. It meets the three-page procedure, and its few slips would not change any decision. | The savings figures are right, the sales flyer's claim is corrected, and weaker cooling at idle is stated plainly. It fits the three-page limit and includes everything the procedure requires. The slips change no decision. | It corrects the sales claim from a third to a quarter, gives per-bus and fleet savings, and answers the idle cooling worry honestly. It meets the procedure's three-page limit, and its few slips change no decision. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated the savings and cooling figures from the raw test data and they match. Both of the customer's questions get a plain, honest answer. The misdated sensor failure is a small slip that changes no result or decision.
- **Nothing** (counts). Recalculating from the raw test data gave the same fuel, dollar and cooling figures. Both of Otis's questions are answered plainly. The misdated sensor failure is a small record slip that changes no result or decision.
- **Nothing**. I recalculated the fuel, cooling and dollar figures from the raw test data and they match. Both of Otis's questions get plain, honest answers. The wrong starting point for the failed sensor changes no result or decision.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The report and message say an outlet air sensor was out from just after the first test of the current unit. The run log shows it was dropped from the fourth run on. No result changes, but the test record names the wrong runs. *(fact or figure)*

The verdict: The report answers both questions plainly and correctly: about a quarter less A/C fuel, not a third, and slightly weaker cooling at idle. The figures hold up when recalculated from the test data. The only error is the wrong starting run for a failed sensor.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | better |
| What it does best | Answers both of Otis's questions plainly on page one, with correct figures traced by live formulas back to the raw bench scans. | It answers both of Otis's questions plainly up front, with correct figures traceable through live formulas back to the raw bench data. | It answers both of Otis's questions plainly on page one, with correct figures traced by live formulas back to the raw bench data. |
| What holds it back | The report says an outlet air sensor failed after the first run, but the log shows it was dropped from the fourth. | The report misstates when the outlet air sensor dropped out, and its back pages are dense with lab figures for a non-lab reader. | The test record names the wrong runs for the failed outlet air sensor, and the later tables are dense for a non-lab reader. |
| Why this grade | It corrects the "one third" claim to a quarter, says honestly that idle cooling is slightly worse, follows the procedure within three pages, and warns Kathleen about the flyer. The only confirmed slip changes no result. | Recalculating from the raw test data gave the same results. It corrects the "a third" claim, admits the new unit cools slightly less at idle, and meets the three-page procedure. The one slip changes no result. | The savings and cooling answers are right, candid about the flyer's claim, and follow the company procedure within three pages. The workbook is fully traceable. The only confirmed slip is a minor sensor note that changes no result. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recalculated all 22 runs from the raw bench exports using the TP-114 formulas. Capacity, shaft and electrical power, COPs, discharge air and gal/h match the workbook and report Tables 2 and 3.
- Recalculated the seasonal fuel from the map and hours: 4,014 gal against 3,031 gal, saving 983 gal, 24.5%, \$3,008, or 70 gal and \$215 per bus. It matches.
- Recalculated each bus: lowest saving 50 gal (406), highest 82 gal (411). The splits by temperature band (56/36/8% of hours; 29/22/16% saved) match.
- Compared the workbook data sheets, fuel map and hours with inputs/ cell by cell. No differences and no error values.
- Traced the workbook formulas: V03 is excluded, V03R is used, and the U-85 runs are averaged. All are live links.
- Checked the U-85 repeats (worst 1.2%) and the heat balance with the clutch engaged (worst 3.6%). Both are within TP-114 limits and stated correctly.
- Checked the sensitivity figures: 23 gal for full seasons, about 40 gal for matched idle cooling, 915 to 1,051 gal for 3% shaft power, and 1.2% hot idle gap with blower heat. All are supported.
- Checked the TP-114 section 8 reporting items, the three-page limit, plain-terms opening, Figure 1 and page layout. All are present and readable.
- Compared the test article, date, void run and sensor statements with the run log. All agree except when the outlet sensor failed.

Inspector 2:

- Rebuilt all 23 runs scan by scan from both CSV exports with my own code (ASHRAE moist air, TP-114 section 6): capacity, discharge air, shaft and electrical power, engine power and both COPs match Tables 2 and 3 at all ten points
- Recalculated A/C fuel from the EM-073-02 map, linear in torque at 650/1500/2100 rpm with the base loads: every gal/h figure matches
- Recalculated the season from Otis's 210 rows of hours: 11,198.5 h, 4,013.6 vs 3,030.6 gal, 983 gal and \$3,008 saved, 24.5%, 70.2 gal and \$215 per bus; all match
- Checked mode subtotals, temperature shares (56/36/8%) and savings (29/22/16%), and the per-bus range (bus 406 at 50 gal, bus 411 at 82 gal): all match
- Checked run handling: V03 is excluded and V03R used, U-85 is averaged, repeats agree within 1.2%, and the worst clutch-on heat balance is 3.6%; all as stated
- Checked the side figures: 23 gal for full seasons, about 40 gal at matched idle cooling, 920 to 1,050 gal bench range, and 1.2% hot idle gap with blower heat; all reproduce
- Compared the workbook data, fuel map and hours sheets with the inputs: no changed values. Scan formulas are consistent down every row, the chain to the Summary is live, and there are no error cells
- Checked the report against TP-114 section 8 and the brief: opens with a plain answer, three pages, all required results and checks present, capacity difference shown beside the fuel result, both of Otis's questions answered
- Checked serial numbers, dates, charge, weights, displacement and sensor history against the run log: all correct
- Viewed all three report pages, Figure 1 and the main workbook pages: readable, no overlaps, and the chart labels match the data
- Checked the claims in message.md against the files: all supported

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Seasonal A/C fuel for the 14 buses: PR-45C about 4,014 gal, PR-45V about 3,031 gal. Saving about 983 gal, 24.5%. From gal/h at the nine seasonal points times 11,198.5 fleet A/C hours by mode and temperature band (TP-114 sections 6 and 7).
   - The work **agrees**
2. Per bus: about 70 gal a season (800 A/C hours average). At \$3.06/gal that is about \$215 per bus and \$3,008 for the fleet. Buses 406 and 413 had part seasons, so their own savings are lower (about 50 and 63 gal).
   - The work **agrees**
3. The flyer's 'about a third' is not met on this duty: the result is about a quarter. The largest saving at any seasonal point is about 30% (I-75 and H-75), the smallest about 14% (H-95).
   - The work **agrees**
4. A/C fuel, gal/h, PR-45C / PR-45V: I-75 0.257/0.179, U-75 0.306/0.223, H-75 0.363/0.255, I-85 0.279/0.208, U-85 0.488/0.396, H-85 0.593/0.458, I-95 0.304/0.241, U-95 0.567/0.480, H-95 0.764/0.656. I-110 0.341/0.281, outside the season total.
   - The work **agrees**
5. Idle cooling on hot days: PR-45V is slightly weaker. I-95 26,450 vs 25,620 Btu/h (-3.1%, discharge 65.4 vs 65.7 F); I-110 26,430 vs 25,750 Btu/h (-2.6%, discharge 71.3 vs 72.0 F). Both exceed the 2% repeatability limit. Neither unit reaches 55 F at idle. I-75 is -5.2% and I-85 -4.1%.
   - The work **agrees**
6. Moving: cooling equal within repeatability at 75 and 85 F ambient; at 95 F the PR-45V gives about 3.7% more (U-95) and 5.9% more (H-95).
   - The work **agrees**
7. Checks: U-85 repeats agree within about 1.2% on capacity and shaft power for both units. Steady-point heat balance is within 5% everywhere (largest about +3.6% at V10). Run V03 is void and V03R is used for H-75.
   - The work **agrees**
8. System COP, PR-45C / PR-45V: for example U-85 1.94/2.40, H-75 1.67/2.40, I-110 1.94/2.30. At idle most of the gain comes from brushless fans and blowers (I-75 electrical power 0.90 to 0.43 kW), not the compressor (1.41 to 1.30 kW).
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
