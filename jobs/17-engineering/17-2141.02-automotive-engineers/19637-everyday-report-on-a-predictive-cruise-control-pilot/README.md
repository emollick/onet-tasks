# Report on a predictive cruise control pilot

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Automotive Engineers](../README.md) › everyday assignment for O\*NET task 19637

> **O\*NET task:** Research computerized automotive applications, such as telemetrics, intelligent transportation systems, artificial intelligence, or automatic control.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Analyze a twelve-week truck telematics pilot of predictive cruise control and write the research report and workbook recommending which freight lanes should get it. |
|:---|:---|
| Employer (invented) | Wabash Erie Freight System (less-than-truckload carrier), Fort Wayne, IN |
| To hand over | Word research report and Excel analysis workbook |
| Time a person needs from scratch | **36 hours** (three estimates: 30, 36, 36) |
| Left for a person after the AI | **40 minutes**, so 98.1% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 40 minutes, 40 minutes, 50 minutes) |
| Mistakes that matter | **1**, and 1 harmless slip |
| The AI worked for | 15 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **MEMO**
>
> **To:** Adaeze Turner, Vehicle Technology Research  
> **From:** Kathleen Berry, Director, Vehicle Technology Research  
> **Date:** September 14, 2026  
> **Subject:** Predictive cruise pilot report for the Equipment Council
>
> Adaeze,
>
> Thank you for picking this up from Samir. He set the pilot up with real care before he moved to the yard tractor project, and the drivers stuck with it for all twelve weeks. Now we get to find out what it taught us.
>
> Please analyze the pilot data and write the research report for the Equipment Council, which meets September 29. Arthur Daniels chairs it. He and two others know trucks inside out, and the rest come from operations and finance.
>
> The Council wants to know:
>
> - how much fuel predictive cruise saved on our roads, where it saved it, and how sure we are
> - what it did to running time, and how the drivers used it
> - which of the 18 lanes on Susan Andrews's list should get it in fiscal 2027, using the three tests in Samir's plan, and what that would cost and save in a year
> - what you think we should do next, including anything still worth studying
>
> Please send me two files:
>
> 1. The report, as a Word document, with the charts and tables the Council needs to follow the argument. Put your recommendation up front.
> 2. The analysis workbook, in Excel, so Judith Sanders in Finance can trace the lane figures and change the diesel price if she needs to.
>
> Everything is in the folder: Samir's plan, the two telematics exports with Duane Begay's reference tables, Susan's lane list, the supplier's bulletin and quote, and the driver comments Angela Mendez gathered. The telematics exports are in metric. Please report in miles, gallons and pounds.
>
> If the answer turns out to be "only on some lanes" or "not worth it," that is just as useful to us as a yes. I'm looking forward to reading it.
>
> With thanks,  
> Kathleen

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Halvorsen\_Gradeline\_bulletin\_and\_quote\_Q-26-3381.pdf](inputs/Halvorsen_Gradeline_bulletin_and_quote_Q-26-3381.pdf) · PDF, 5 KB
- [VTR-2026-014\_PCC\_pilot\_plan\_RevB.docx](inputs/VTR-2026-014_PCC_pilot_plan_RevB.docx) · Word document, 40 KB
- [driver\_comments.eml](inputs/driver_comments.eml) · email, 2 KB
- [fy27\_linehaul\_lanes.xlsx](inputs/fy27_linehaul_lanes.xlsx) · Excel workbook, 8 KB
- [pcc\_pilot\_legs.csv](inputs/pcc_pilot_legs.csv) · CSV table, 94 KB
- [pcc\_pilot\_reference.xlsx](inputs/pcc_pilot_reference.xlsx) · Excel workbook, 11 KB
- [pcc\_pilot\_segments.csv](inputs/pcc_pilot_segments.csv) · CSV table, 217 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [PCC\_pilot\_analysis\_workbook.xlsx](output/PCC_pilot_analysis_workbook.xlsx) · Excel workbook, 661 KB
- [PCC\_pilot\_report.docx](output/PCC_pilot_report.docx) · Word document, 392 KB

PCC\_pilot\_report.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="PCC_pilot_report.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="PCC_pilot_report.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Kathleen,
>
> The Council report (Word, 9 pages) and the analysis workbook (Excel) are ready. The answer is "only on some lanes": 9 of the 18 lanes pass all three tests, 76 tractors in all.
>
> **Lanes that pass:** RIC-CAR, CRW-CLT, CIN-KNX, RIC-NST, KNX-ATL, IND-NSH, CAR-SBR, CMH-CRW and PNB-KCY.
>
> - **Fuel:** Predictive cruise saved 2.2% on rolling road (95% range 1.9 to 2.5) and 3.4% on mountain road (2.8 to 4.0). We found no provable saving on flat road. Two of our own pilot lanes, FTW-RIC and FTW-LOU, do not pass.
> - **Running time:** No lane runs more than about half a percent longer.
> - **Money, at \$3.92 diesel:**
>
> | For the 76 tractors | |
> |---|---|
> | Activation, paid once | \$94,240 |
> | Map service, per year | \$14,136 |
> | Diesel saved, per year | about \$144,100 |
> | Payback | about 9 months |
>
> - **How firm the list is:** The same nine lanes pass at any diesel price from \$3.03 to \$8.46.
>
> **Before the meeting**
> - **Driver use is the main risk.** One of the three mountain drivers shut it off because the truck ran out too far downhill with two trailers. That tractor saved less than half what the other two did. I recommend reviewing downhill speeds before switching it on for the eight lanes with mountain miles. The export has no speed records, so Duane would need to pull them.
> - **The mountain figure rests on three tractors, in summer.** The report recommends a 12-week check on the three closest lanes, run in cold weather.
> - **December 31 matters twice.** Halvorsen's quote expires and the nine pilot licences end that day. The folder doesn't say when fiscal 2027 starts, so please check that the order can go in before then.
>
> **My assumptions**
> - The dollar figures assume a full year with all 76 tractors running, before sales tax and shop time.
> - The action leads and dates in section 8 are my proposals; none of those people has agreed to them yet.
>
> Judith can change the diesel price in the yellow cell on the Inputs sheet, and every lane figure recalculates. The confidence ranges were calculated outside Excel and entered as values, but a Checks sheet reproduces the fuel savings themselves.
>
> Files are in output/:
> - PCC_pilot_report.docx
> - PCC_pilot_analysis_workbook.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 40 minutes | 1 | 1 |
| Without it | 60 minutes | 2 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The nine-lane choice, costs and savings follow the Council's tests and trace through the workbook. The slips concern a side check, a later option and a price table with its own instructions; none changes the decision.
- **Nothing** (the middle answer). The lane choice, costs and main savings match the source data and follow the agreed tests. The known slips sit in side remarks; the report already warns that the mountain figure is thin, and no decision would change.
- **Nothing**. The fuel savings reproduce from the raw pilot data, and lane choices and costs follow the agreed tests. The known slips sit in a side check, an optional later step and a self-explanatory sheet; none changes the Council's decision.

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **55 minutes**
  - Recalculate the three-tractor mountain range, correct it in the report text, both tables and workbook, update the low-end lane results, and say the saving is unproven on that view. (40 minutes)
  - Rewrite the closest-lanes advice: end map service only if yearly fuel savings fall below the \$186 fee, about 47 gallons per tractor; use the payback result for future purchases. (15 minutes)
- **60 minutes** (counts)
  - Recalculate the range with the correction for three tractors, say the mountain saving is unproven on that view, and update the report text, both tables and the workbook. (45 minutes)
  - Rewrite the advice so a lane keeps its map service while yearly fuel savings exceed the \$186 fee, and a missed payback only stops further activations. (15 minutes)
- **75 minutes**
  - Recalculate the per-tractor ranges, then correct the report's wording, both affected report tables and the workbook's results and what-if sheets, saying the mountain saving is unproven on that view. (60 minutes)
  - Rewrite the advice so map service ends only where yearly fuel savings fall below the \$186 fee, about 47 gallons; a missed payback should instead stop further activations. (15 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The report says the mountain saving stays above zero (0.02 to 1.15 gallons per 100 miles) even if each tractor counts once. With only three mountain tractors the correct range is about -0.06 to 1.23, so on that stricter view the saving is unproven. *(fact or figure)*
2. If a closest lane misses the 18-month payback figure after 12 weeks, the report suggests ending its map service. The \$1,240 activation is already spent by then, so a lane just short would still save far more than the \$186 yearly fee. *(reasoning or advice)*

Slips that would do no harm:

1. The workbook's Read me says changing the one diesel price cell also updates the Diesel price sheet, and the report says everything recalculates. That sheet runs on 13 typed prices and does not move; its own note says to edit those. *(wording)*

The verdict: The nine-lane recommendation, costs and savings are correct, clearly presented and traceable in the workbook. However, the report overstates how certain the mountain saving is under its strictest check, and its fallback for weak lanes ignores that the activation money is already spent.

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
| What it does best | It gives a clear nine-lane decision up front, backed by load- and weather-adjusted savings and a formula-driven workbook Finance can trace. | Gives a clear, traceable nine-lane decision, with fuel savings adjusted for load and weather and the Council's three tests applied correctly. | It turns messy pilot data into a clear, traceable nine-lane decision, following the plan's rules and adjusting fuel savings for load and weather. |
| What holds it back | It overstates certainty on mountain savings, which rest on three tractors, and suggests dropping service on near-miss lanes after activation is already paid. | It overstates certainty on the mountain saving, saying it stays above zero on the strictest view when three tractors cannot prove that. | It overstates certainty on the mountain saving in the strictest check, and suggests ending service on near-miss lanes after activation is already paid. |
| Why this grade | The lane list, costs and savings follow the agreed tests and can be used as they stand. The errors sit in a side check and a follow-up suggestion, and neither changes which lanes are recommended. | It answers every question, puts the decision first, and backs it with sound statistics and live lane formulas. The errors sit in a side check and a follow-up suggestion; neither changes which lanes pass or what they cost. | The Council gets a clear, correct lane list with costs, savings, risks and next steps, backed by a working spreadsheet. The confirmed errors sit in a side check and a follow-up suggestion, and do not change the decision. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The lane list, costs and savings follow the agreed tests and trace through the workbook. The slip affects only a secondary worst-case check, already described as not paying back, and changes no recommendation.
- **Nothing** (the middle answer). The lane list, costs and savings follow the agreed tests and trace through the workbook. The one wrong range sits in a side check already flagged as resting on three trucks; correcting it changes no recommendation.
- **Nothing**. The lane list, costs and savings follow the agreed tests and trace through the workbook. The faulty side check slightly overstates certainty on mountain roads, but the report already calls that figure its weakest, and no decision changes.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **40 minutes**. Recalculate the three-tractor mountain range, state that it includes zero, soften the confidence wording, and update the report tables and workbook low-end scenario that use the old figure.
- **40 minutes** (counts). Recalculate the three-tractor range, say it includes zero so it proves no mountain saving alone, and correct the report's text, two tables, and the workbook's results and what-if sheets.
- **50 minutes**. Recalculate the range properly for three tractors, correct it in the report's text and tables and the workbook's what-if figures, and say this check does not prove a mountain saving.

### Confirmed mistakes

Mistakes that matter:

1. The report says the mountain saving stays above zero (0.02 to 1.15 gallons per 100 miles) even if each tractor counts once. With only three mountain tractors the range is about -0.07 to 1.24, so that check does not prove a saving. *(fact or figure)*

Slips that would do no harm:

1. The worst-case row in the what-if table (\$46,900 a year, 24.1 months to pay back) uses that wrong mountain figure. With no mountain saving it would be about \$44,400 and 25.5 months, and slightly worse at the true low end. *(fact or figure)*

The verdict: The report picks the right nine lanes, with sound costs, savings and paybacks that Finance can trace. Its one real fault is overstating certainty about mountain savings: on its strictest check, the three-tractor evidence does not rule out zero.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | better |
| What it does best | Gives a clear, traceable nine-lane decision from properly cleaned and adjusted pilot data, with costs, risks and next steps up front. | It gives a clear, traceable nine-lane decision with costs, adjusts for load and weather, and links one driver's downhill concern to the savings risk. | Gives the Council a clear nine-lane answer with costs up front, backed by a careful load-and-weather-adjusted analysis and a workbook Finance can trace. |
| What holds it back | It claims the mountain saving stays above zero even counting each tractor once, which three tractors cannot prove. | It wrongly says the mountain saving stays above zero when each tractor counts once, overstating certainty on three tractors' evidence. | It says the mountain saving stays above zero even when each tractor counts once, but with only three tractors that check does not prove it. |
| Why this grade | It answers every question, applies the agreed tests correctly and gives Finance a working model. The one overstated reliability check sits beside a plain warning about three tractors and does not change which lanes are chosen. | It answers every question the Council asked, follows the pilot plan's rules, and gives Finance a working price cell. The one real error sits in a side check already flagged as weak, and changes no lane decision. | The lane list, costs and savings follow the agreed tests and can be traced. It catches the driver and downhill risk many would miss. One overstated side check on mountain savings does not change the recommendation. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Applied the plan's five exclusion rules to pcc\_pilot\_legs.csv: 87 legs out, 953 kept, 220,366 miles, 469 on and 484 off. All match, and so do the counts by rule.
- Re-ran the regression by terrain class, clustered by tractor-week: flat 0.026, rolling 0.317, mountain 0.587, with the same intervals. Matches.
- Re-ran the lane fuel savings, running time, braking and driver-use figures, including D-1882's low use from Richmond south. All match.
- Re-ran the bid-driver, week-level, mile-weighted and leave-out-a-tractor checks. All match, and dropping any one tractor leaves the rolling and mountain savings above zero.
- Re-ran the whole-tractor interval in Table 9. Rolling matches and flat is slightly narrow. Mountain does not match: the correct interval includes zero.
- Checked all 18 lanes against the lane list, quote and planning values: payback, three tests, 76 tractors, \$94,240, \$14,136, \$144,075. All correct.
- Recalculated the workbook at \$3.00 and \$3.92 diesel: 8 and 9 lanes pass, no formula errors, all checks read OK.
- Checked the price break points (\$3.03 and \$8.46), the rule-of-thumb miles, the cushions and the 10-year flat payback. All correct.
- Compared the quote terms, the 4 mph and 2 mph bands, the 67 mph cruise limit, the log dates and the driver comments with the inputs. All correct.
- Looked at all nine report pages: the charts are readable and agree with the tables.

Inspector 2:

- Re-applied the five exclusion rules to the raw leg export: 1,040 legs, 87 out, 953 kept (469 on, 484 off), 220,366 miles. Matches.
- Re-ran the fuel regression by terrain from the segment export: flat 0.026, rolling 0.317, mountain 0.587 gal/100 mi. The tractor-week ranges match to within about 0.001.
- Re-ran running time, braking, share of time active, the per-segment, per-tractor and per-lane savings, and the alternative analyses I could repeat. All match except the whole-tractor interval on mountain road.
- Recomputed the mountain interval with whole tractors as clusters, using CR1, CR2, CR3 and a plain t interval on the three tractor savings. Every version includes zero; the report says it does not.
- Rebuilt all 18 lanes from the lane list and quote: gallons, payback, pass/fail, 76 tractors, \$94,240, \$14,136, \$144,075. All match.
- Checked the break-even prices (\$3.03 and \$8.46), the rolling and mountain mile rules of thumb, the margins and the \$126,000 to \$162,000 range. All correct.
- Changed the diesel price to \$3.00 in the workbook and recalculated: PNB-KCY drops out, eight lanes pass, no errors and no failed checks.
- Checked driver comments, pilot log entries, the quote and the bulletin against the report. Consistent.
- Viewed all nine report pages: charts are legible and agree with the tables.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Valid legs: 953 of 1,040 (469 on, 484 off). 87 drop out under the plan's section 5 rules. Counts by rule, with overlaps: substitute tractor 61390 10, MIXED setting 2, coverage under 95% 21, distance off by more than 3% 26, active regeneration 47. Logged pcc\_mode overrides the schedule for 61418 on June 15-16.
   - The work **agrees**
2. Fuel saving by terrain, pooled gal/100 mi off vs on: Flat 13.49 vs 13.46 (0.25%), Rolling 14.72 vs 14.40 (2.2%), Mountain 17.06 vs 16.55 (3.0%). Adjusted for weight, temperature, segment, direction and tractor, with tractor-week clustering: Flat 0.2% (95% CI -0.2 to 0.5, not shown), Rolling 2.2% (2.0 to 2.5), Mountain 3.4% (2.8 to 3.9). Other sound methods should land within about 0.4 points, though intervals may be wider.
   - The work **agrees**
3. Fuel saving by pilot lane, pooled / adjusted: FTW-RIC 1.2% / 0.6%, FTW-LOU 0.4% / 0.8%, CIN-KNX 2.6% / 2.9%. Flat terrain is credited at zero under Test 1.
   - The work **agrees**
4. Running time with the feature on: Flat about -0.1%, Rolling about +0.4%, Mountain about +0.6%. CIN-KNX, the longest increase among pilot lanes, is about +0.6%. All 18 lanes pass the 1.0% test.
   - The work **agrees**
5. Use when on: predictive cruise active about 77% of running time on flat, 70% on rolling, 48% on mountain (69% overall). Driver D-1882 used it about 23% of the time on mountain segments against about 61-63% for the other CIN-KNX drivers, which matches his comment. Brake applications per 100 miles fall about 20% on rolling (16.7 to 13.4) and 21% on mountain (37.9 to 29.9), with no real change on flat.
   - The work **agrees**
6. Nine of 18 lanes pass all three tests: CIN-KNX, IND-NSH, CMH-CRW, CRW-CLT, KNX-ATL, RIC-CAR, RIC-NST, CAR-SBR, PNB-KCY. Paybacks run from about 6 to 13.5 months. The other nine fail on payback: RIC-BUF and FTW-LOU are nearest at about 49 to 53 months, and FTW-CHH, FTW-ROM and CHH-OAK never pay back. The same nine pass with pooled or adjusted savings.
   - The work **agrees**
7. Cost and yearly value for the nine lanes: 76 predictive-capable tractors x \$1,240 = \$94,240 activation, plus 76 x \$186 = \$14,136 a year service. Saving about 34,500 gal a year (pooled) to 37,200 gal (adjusted), worth \$135,000 to \$146,000 at \$3.92. Net of service about \$121,000 to \$132,000 a year, so the group pays back in about 9 months. Lane miles are one-way miles x 2 x round trips x 51 weeks, shared evenly over all assigned tractors, with only capable tractors counted.
   - The work **agrees**
8. The six pilot tractors on FTW-RIC and FTW-LOU do not qualify, so their loaned licences lapse on December 31, 2026. The three on CIN-KNX are among the 12 to be bought at the quoted price.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
