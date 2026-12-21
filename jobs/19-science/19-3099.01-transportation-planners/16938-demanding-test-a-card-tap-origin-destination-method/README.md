# Test a card-tap origin-destination method

[All jobs](../../../README.md) › [Science](../../README.md) › [Transportation Planners](../README.md) › demanding assignment for O\*NET task 16938

> **O\*NET task:** Develop or test new methods or models of transportation analysis.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Test and repair a method that infers where bus riders travel from card taps, then advise a transit board on adopting it and on its 2027 survey. |
|:---|:---|
| Employer (invented) | Lakeshed Transit Data Cooperative, Grand Rapids, MI (client: Thornapple Valley Transit Authority) |
| To hand over | Word report of up to ten pages, completed Excel results workbook, and a Python or R script |
| Time a person needs from scratch | **68 hours** (three estimates: 60, 68, 72) |
| Left for a person after the AI | **65 minutes**, so 98.4% of a person's time is saved (three judges: 60 minutes, 65 minutes, 70 minutes) |
| Mistakes that matter | **4**, and 4 harmless slips |
| The AI worked for | 19 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **To:** Carlos Boyd, Senior Transportation Planner, Lakeshed Transit Data Cooperative, Grand Rapids (c.boyd@lakeshedtransitdata.org)  
> **Cc:** Patricia Wang, Executive Director (p.wang@lakeshedtransitdata.org)  
> **From:** Doris Gonzalez, Director of Planning, Thornapple Valley Transit Authority  
> **Date:** Monday, 17 August 2026  
> **Subject:** Agreement TVTA-LTDC 2026-03: test of the card-based origin-destination method
>
> Dear Mr. Boyd,
>
> Under our agreement of 6 March, I write to request the test of the card-based origin-destination method described in Mr. Lucas's note, version 1.2. The records for 20-24 April 2026 and the other documents you will need are attached.
>
> Please run the method as written and report it against the four tests in Schedule B. Where you find that it should be changed, please change it, run your version on the same week and report that against the same tests.
>
> Our Board meets on 23 September. It must decide whether to adopt the method and whether the on-board survey planned for October 2027, estimated at \$180,700, should go ahead in full, be made smaller or be cancelled. I should be grateful for your plain advice on both questions. If you advise a smaller survey, please say how many questionnaires, from which riders, and at what cost.
>
> We ask for three items by Friday, 28 August:
>
> 1. A report in Word, no longer than ten pages, addressed to me. Its first page should be one that our General Manager, Matthew Carlson, can put before the Board as it stands. The remainder should set out the method you recommend, in enough detail for Mr. Lucas to run it himself next year, together with the evidence for your conclusions and the limits on its use.
> 2. The results workbook in Excel, using the attached template. The zone table should show average weekday linked trips for all riders, including those who pay cash. You may add sheets and columns.
> 3. The script, in Python or R, that produces the workbook figures from the files as supplied.
>
> Mr. Lucas will be on leave until September, and I will be travelling, so please proceed on the documents as they stand and state any assumption you have had to make.
>
> Yours sincerely,
>
> Doris Gonzalez  
> Director of Planning  
> Thornapple Valley Transit Authority
>
> Attachments: od_method_note_v1.2.docx; acceptance_protocol_schedule_B.pdf; card_taps_2026-04-20_to_24.csv; stop_events_2026-04-20_to_24.csv; stops.csv; route_stop_sequence.csv; onboard_survey_2025_final_report.pdf; onboard_survey_2025_records.csv; apc_weekday_summary_FY2026.xlsx; rider_guide_timetables_jan2026.pdf; od_results_template.xlsx

Files that came with it ([all of them as text](inputs-as-text.md)):

- [acceptance\_protocol\_schedule\_B.pdf](inputs/acceptance_protocol_schedule_B.pdf) · PDF, 5 KB
- [apc\_weekday\_summary\_FY2026.xlsx](inputs/apc_weekday_summary_FY2026.xlsx) · Excel workbook, 17 KB
- [card\_taps\_2026-04-20\_to\_24.csv](inputs/card_taps_2026-04-20_to_24.csv) · CSV table, 802 KB
- [od\_method\_note\_v1.2.docx](inputs/od_method_note_v1.2.docx) · Word document, 38 KB
- [od\_results\_template.xlsx](inputs/od_results_template.xlsx) · Excel workbook, 12 KB
- [onboard\_survey\_2025\_final\_report.pdf](inputs/onboard_survey_2025_final_report.pdf) · PDF, 10 KB
- [onboard\_survey\_2025\_records.csv](inputs/onboard_survey_2025_records.csv) · CSV table, 125 KB
- [rider\_guide\_timetables\_jan2026.pdf](inputs/rider_guide_timetables_jan2026.pdf) · PDF, 34 KB
- [route\_stop\_sequence.csv](inputs/route_stop_sequence.csv) · CSV table, 4 KB
- [stop\_events\_2026-04-20\_to\_24.csv](inputs/stop_events_2026-04-20_to_24.csv) · CSV table, 1.8 MB
- [stops.csv](inputs/stops.csv) · CSV table, 13 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [od\_method.py](output/od_method.py) · Python code, 57 KB
- [od\_method\_report.docx](output/od_method_report.docx) · Word document, 96 KB
- [od\_results.xlsx](output/od_results.xlsx) · Excel workbook, 44 KB

od\_method\_report.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="od_method_report.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="od_method_report.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> **To:** Doris Gonzalez, Director of Planning, Thornapple Valley Transit Authority  
> **Cc:** Patricia Wang  
> **Subject:** Agreement TVTA-LTDC 2026-03: test of the card-based origin-destination method
>
> Dear Ms. Gonzalez,
>
> I attach the report (seven pages, the first for Mr. Carlson to put before the Board), the results workbook and the script.
>
> **Our advice**
> 1. **Adopt the method in its revised form, not version 1.2 as written.** Use it for planning, for annual linked trips and for the travel model's trip table. It cannot supply trip purpose, means of access or Title VI characteristics.
> 2. **Make the October 2027 survey smaller; do not cancel it.** We advise 600 questionnaires, 350 from cash riders and 250 from card riders, across all eight routes. The cost is \$102,300, which is \$78,400 less than planned.
>
> **The revised method misses two of the four tests; the version as written misses only one.**
>
> | Test | As written | Revised |
> |---|---|---|
> | 1. Taps given an alighting stop | 85.0%, met | 93.8%, met |
> | 2. Trip length by route | 7 of 8 routes outside, not met | 8 of 8 routes outside, not met |
> | 3. Boardings per linked trip (survey 1.49) | 1.51, met | 1.26, not met |
> | 4. Zone table, R² | 0.86, met | 0.87, met |
>
> We still advise the revised version, because the survey figures behind tests 2 and 3 are wrong:
> - **Short rides:** the survey under-counted them. It reports 4.21 miles per boarding, against 3.34 from the passenger counters in the same month.
> - **Two-bus trips:** the survey counted each of them twice.
>
> With both faults corrected, the revised method is within 10 percent of the survey on every route. It also gives the same 1.26 boardings per trip.
>
> **Before the Board meets**
> - **Trip totals will rise about 18 percent with no change in ridership.** The test week gives 3,671 weekday trips, against 3,110 if boardings are divided by 1.49.
> - **Please have your civil rights officer confirm the Title VI position.** As I understand the federal circular, its five-year survey rule applies to agencies with 50 or more peak vehicles, and you have 23. I could not check the current text.
> - **Three farebox clocks need resetting.** Buses 1904, 1907 and 2103 were four to eight minutes out all week.
>
> **Main assumptions**
> - Every boarding without a tap is treated as cash. These are 41 percent of boardings, and their trips are estimated from the passenger counters.
> - The share of cash riders who change buses comes from 139 questionnaires in the 2025 survey.
> - The survey margins of error include a 30 percent allowance of our own.
> - The survey contractor should confirm that the \$98 rate holds when questionnaires are set by type of payment.
> - Only one April week has been tested.
>
> Run as written, the script reproduces the headline results in Mr. Lucas's note. Section 4 of the report sets out each step for him to run next year. No card numbers appear in the report or the workbook.
>
> Yours sincerely,
>
> Carlos Boyd  
> Senior Transportation Planner, Lakeshed Transit Data Cooperative
>
> Files are in output/:
> - od_method_report.docx
> - od_results.xlsx
> - od_method.py

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **60 minutes**. The calculations rerun correctly and the advice on both Board questions is clear and sound. But the Board page overstates one piece of support, the proposed future tests would mislead, and next year's instructions are incomplete.
  - On the Board page and in the covering message, say the survey was corrected using the method's own ride lengths, so the close match is partly built in. (15 minutes)
  - Rewrite the advice on future tests: judge ride length by an independent measure, and correct the survey for missed short rides too, or the recommended method fails. (25 minutes)
  - Complete next year's running instructions: keep the October 2025 passenger-counter rows, and list every date and typed-in finding in the script that must be changed. (20 minutes)
- **65 minutes** (counts). The advice, figures and script are sound, and the script reruns cleanly. But the Board page overstates one piece of support, and the proposed future tests and rerun instructions would mislead those who follow them.
  - Say on the Board page and in the covering message that the survey was corrected using the method's own ride lengths, so the close match is partly built in. (15 minutes)
  - Rewrite the advice on future tests: use a ride-length check the method is not fitted to, and correct the survey for missed short rides before comparing buses per trip. (25 minutes)
  - Correct the instructions for next year: keep the October 2025 passenger-counter rows, and list every date and typed-in finding in the script that must be changed. (25 minutes)
- **70 minutes**. The advice, figures and costs hold up, and the script reproduces the headline results. But the Board page overstates one piece of evidence, and the proposed future tests and next year's running instructions would mislead those following them.
  - Say on the Board page and in the covering message that the survey was corrected using the method's own ride lengths, so the close match is partly built in. (15 minutes)
  - Rewrite the proposed future tests: check ride length against something independent, and include the short-ride correction when comparing buses per trip, or the method fails. (20 minutes)
  - Correct next year's running instructions: keep the October 2025 passenger-counter rows, and list or automate every typed-in date and finding that must change. (35 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The Board page and covering message cite the match with the "corrected" survey as support for the new method. They do not say the survey was adjusted using the method's own ride lengths, so the match is partly built in. That appears only on page 5. *(reasoning or advice)*
2. The report advises judging trip length against passenger-counter miles in future. The method is already fitted to those counts, so it would pass even with wrong alighting stops. An independent yardstick is needed, such as card riders' ride lengths. *(reasoning or advice)*
3. Next year's instructions say to swap in new files and keep only the old survey. The script also needs October 2025 rows from the old passenger-counter summary. Without them it crashes and saves no workbook. *(does not work)*
4. The report proposes re-scoring buses per trip against the survey counted once per trip. That gives 1.32 against the method's 1.26, still outside the 0.05 tolerance. The report does not warn that its method would fail; the short-ride correction is also needed. *(reasoning or advice)*

Slips that would do no harm:

1. The cash-rider trial is described as hiding where card riders got off. It was in fact given the true number getting off at each stop and the true transfer share, so the near-perfect result overstates how well the cash estimate is proven. *(reasoning or advice)*
2. Dates and some findings are typed into the script. Following the report's instructions next year would give a workbook still labelled April 2026, with this year's results quoted in its notes. The script's own header mentions only some of these. *(does not work)*
3. The report says the assigned stops where nobody was counted getting off are mostly on mid-day trips. Only 41 percent are; the morning has slightly more (186 against 179 of 434). *(fact or figure)*
4. The report says 13 percent of cash riders' trips are medical. Its own workbook shows 12.45 percent, which rounds to 12. *(fact or figure)*

The verdict: The figures are sound, the advice is clear, and it openly says the better method fails more of the agreed tests. But the Board page overstates the supporting evidence, the proposed replacement tests are flawed, and next year's run instructions can crash the script.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | about the same |
| What it does best | It finds the hidden faults in both the method and the survey yardsticks, then gives plain, costed advice while openly admitting two failed tests. | It finds the real faults in both the method and the survey, fixes them, and says openly that its recommended version fails two tests. | It finds the hidden faults in both method and survey, then openly recommends a version that fails two tests, with measured reasons. |
| What holds it back | The Board page cites agreement with a survey corrected using the method's own ride lengths, without saying there that the match is partly built in. | The Board page presents the close match with the corrected survey as proof, without saying the correction used the method's own ride lengths. | The Board page presents the match with the corrected survey as support without saying the correction used the method's own ride lengths. |
| Why this grade | All three items arrive usable, and the script runs and reproduces the results. It catches clock errors, through buses and survey bias that many would miss. The overstated support and next-year instructions need fixing but leave the advice sound. | Both Board questions get plain, costed, well-supported answers. Most professionals would miss several hidden faults found here, such as wrong farebox clocks and double-counted trips. The overstated match and next year's script problems need fixing but leave the advice standing. | All three items are delivered, the script reproduces the workbook exactly, and both Board questions get plain, costed answers. Few planners would find every fault. The overstated match and next year's script instructions need fixing, but neither changes the advice. |

<details>
<summary>1 report that did not hold when checked</summary>

- The stated reason for 600 is that it 'holds the margin for all riders within 5 points'. That depends on an assumed 1.3 allowance for clustering and weighting together. The submission's own corrected 2025 weights already exceed this from weighting alone. With them, 600 questionnaires miss the 5-point target before any clustering is counted. The size reason is therefore not supported.
  - Dropped: The 1.3 allowance is openly labelled an assumption. The 1.53 comes largely from correcting 2025's short-ride loss, which the redesigned survey aims to avoid. Per-trip weighting alone gives ±4.4.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Ran od\_method.py on inputs/: finishes in about 12 s, and every cell matches the submitted workbook. It reproduces the note's 85.0%, 1.51 and 3.24 miles.
- Schedule B tests: 85.0/93.8%, 7 and 8 routes outside, 1.51/1.26 against 1.49, and R² 0.86/0.87 all confirmed. The pass/fail calls are correct.
- Clock errors (buses 1904, 1907, 2103), 1,410 of 1,604 taps and 1,253 terminal taps misplaced, and 15 through trips each way: confirmed against stop events and timetable.
- Transfer rule: 709 a day, all at the Center, 17 min mean wait, 10.8% over 30 min, same count for settings from 75 s to 5 min. All confirmed.
- Survey figures (4.21 miles, 1.49, per-trip 1.32, corrected 1.26, APC 3.34 for October 2025, ride checks) recalculated and agree.
- Survey costs, quota sums (350 and 250) and margins in Table 7 recalculated: the arithmetic is right for the stated 1.3 allowance.
- Computed the real weighting effect from the submission's own corrected survey weights: 1.53 for all riders, 1.42 cash, 1.55 card, before any clustering.
- Replaced card riders' last alighting stops with random later stops and reran: system miles per boarding stayed within 2% of APC.
- Changed the 0.5 seed in the cash estimate (0.001 to flat): the 3,671 total is unchanged and cells of 50 or more move by at most 9%.
- Ran the script on a re-dated four-day April 2027 file: it runs, but the workbook keeps the April 2026 labels.
- Report Table 5 against the workbook zone table: all cells agree. Page images are readable, the report is 7 pages, and no card numbers appear.

Inspector 2:

- Ran od\_method.py on inputs/: it finishes in about 11 s, and every cell of the workbook it writes matches the submitted od\_results.xlsx.
- Method as written: reproduces the note's 85.0%, 1.51 and 3.24 miles. All four Schedule B results for both versions match the report and message.
- Zone table, Table 2, Table 4 and route transfers: report figures agree with the workbook and the script. Totals add up.
- Clock errors (1904, 1907, 2103), 1,410 of 1,604 and 1,253 misplaced taps, 1,175 and 104 flag errors, 17-minute mean wait, one in nine over 30 minutes: all recomputed and correct.
- Transfer rule: settings from 75 s to 300 s all give 3,545 transfers, as claimed.
- Survey reweighting (1.32, 1.26, 3.38 miles, 40% cash, work 49%, shopping 22%, incomes 36% and 22%): recomputed and correct.
- Survey costs, savings, margins of error and route quotas: correct. Quotas sum to 350 and 250.
- Simulated next year's run with an APC summary that has only FY2027 months: the script crashes with a KeyError.
- Ran the script with a four-day week: it runs and divides by four.
- Scrambled the card alighting stops at random (except rides ending at the Center) and re-ran: the all-rider miles per boarding still came out close to APC.
- Checked the report and workbook page images: page 1 stands alone, the report is seven pages, and nothing is cut off.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. INPUT TOTALS: 13,611 taps, 1,450 cards, 23,173 APC boardings in five days (4,635 a weekday). Card share of boardings 58.7% overall; by route 10: 60%, 20: 61%, 30: 68%, 40: 57%, 50: 64%, 60: 63%, 70: 63%, 80: 37%. METHOD AS WRITTEN: alighting stop for 85.0% of taps (Route 40 only 65%); 1.51 boardings per linked trip, so about 3,060 linked trips a weekday; miles per boarding by route 10: 2.57, 20: 3.16, 30: 2.88, 40: 4.23, 50: 5.55, 60: 3.15, 70: 3.69, 80: 1.50; all 3.24. Survey Table 5: 4.58, 3.74, 3.42, 6.87, 6.35, 3.45, 4.30, 1.93; all 4.21. Differences: -44, -16, -16, -38, -13, -9, -14, -22 percent. Test 4 R-squared about 0.86. Tests 1, 3 and 4 are met; Test 2 is not. REVISED METHOD: alighting stop for 92-97% of taps (97% if other days of the same card are used to fill gaps). Changing the distance limit between 0.25 and 1.0 mile hardly matters. Card boardings per linked trip 1.34-1.35. Card miles per boarding before scaling by route: 3.49, 3.22, 2.93, 5.98, 5.52, 3.25, 3.84, 1.60; all 3.67. Scaled to all riders about 3.35. All-rider linked trips: card 13,611/5/1.345 = 2,024 plus cash (4,635 - 2,722 = 1,912)/1.18 = 1,621, total about 3,645, or 1.27 boardings per trip. REVISED AGAINST SCHEDULE B: Test 1 met; Test 2 not met (card figures: only Route 60 is within 10%; scaled to all riders, no route is); Test 3 not met (1.27 all riders or 1.345 card, against 1.49); Test 4 met, about 0.86 with the weights as the protocol says and about 0.92 with weights divided by boardings. So the better method passes fewer tests, which is the central finding the client must be told. ZONE TABLE, reference daily values with fair ranges: 02 to 02 about 450-490 (390-560); 03 to 03 about 300-320 (260-370); 09 to 09 about 440-470 (380-540); 10 to 10 about 290-310 (250-360); 06 to 06 about 92-101 (75-120). Cells involving zone 01 vary more, since they depend on how cash transfers at the Transit Center are treated; do not mark these down if the treatment is stated. CARD TRANSFERS A DAY: none between Routes 10 and 40, since those riders stay aboard; onto Route 50 about 46; largest pairs are 70 to 10 about 33, 10 to 60 about 29, 10 to 70 about 27 and 60 to 10 about 27. SURVEY: linked weighting (weight divided by boardings\_in\_trip) gives 1.32 overall, cash 1.18, card 1.42. Survey cash share 36% against about 41% from APC less taps. October 2025 APC miles per boarding: Route 20 2.95, 30 2.79, 50 5.27, 60 2.85, 70 3.50, 80 1.57, Routes 10 and 40 pooled 4.01, all 3.34. April 2026 is 3.35, so season does not explain the gap. INDEPENDENT CHECK: inferred alightings by stop, raised only by route boardings and leaving out the Transit Center, against APC offs: R-squared about 0.73 as written and about 0.89 revised. Other sound checks are acceptable. Once an estimate is scaled to both ons and offs at each stop of a line, average trip length is fixed by arithmetic, so agreement with APC on that measure is not evidence. DECISIONS: adopt the revised method for planning, connections and annual linked trips; amend Schedule B to use APC passenger miles and reweighted survey figures; keep a smaller survey for purpose, access, race, ethnicity, income and cash riders. Cost is \$43,500 + \$98 x n: 400 = \$82,700; 500 = \$92,500; 600 = \$102,300; 800 = \$121,900. ALTERNATIVES: proportional fitting by line, route-period factors with separate cash treatment, or trip-chaining with a probability model are all acceptable if the figures fall in the ranges. A case for a somewhat larger survey (up to about 1,000) is acceptable if the precision argument supports it. Saying the federal Title VI survey duty applies only to agencies with 50 or more peak fixed-route vehicles in large urban areas (this one has 23) is correct and welcome but not needed.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Farebox clocks. The method note says clocks are set at pull-out, but on vehicles 1904, 1907 and 2103 only about 24-37% of taps fall while a door is open, against 99-100% on every other bus. Shifting each bus's taps until they fall inside door-open periods recovers the offset. The nearest-door-open rule also misplaces about 10% of taps on the sound buses, mostly where a bus waits at a terminal; matching to the open-to-close period and the signed route cures that.
- Through-running. The timetable notes say Route 40 buses continue as Route 10 and the reverse. The stop events show the same block and vehicle and a load that is not zero at the Transit Center (about 245 riders a day stay aboard). The note limits the search to one trip\_id, so these riders are lost and then quietly spread over other trips in the expansion. The overall 85% hides a rate of about 65% on Route 40.
- Transfers. The fare rule allows any bus in any direction for 90 minutes, so the flag counts short errands as transfers (about a quarter of flagged taps are boardings of the same route). A fixed 30-minute limit errs the other way: about 45% of real transfers onto hourly Route 50 wait longer than that. The rule has to follow the buses available.
- Two wrong numbers that agree. The survey's 1.49 counts two-bus trips twice and the method's 1.51 counts errands as transfers. Both are too high and Test 3 is met by accident. Correcting the method makes it fail the test.
- Survey bias. On-board surveys miss short rides because people lack time to fill in the form. The refusal table, the unfinished count and the APC monthly workbook together prove it. The APC is credible: 118 ride checks in the same workbook agree within about 1%. Routes 10 and 40 must be pooled for this comparison (APC 4.01, survey 5.26), since APC credits miles to the signed route and the survey to the route boarded.
- Cash riders. They leave no tap, make shorter trips and transfer less. One system factor, or one card transfer rate for all, misstates linked trips. The card data give the card rate and the reweighted survey gives the cash rate.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 8 | Faulty farebox clocks on three buses are found, measured and corrected before taps are matched to stops. | Names vehicles 1904, 1907 and 2103 and gives offsets near +5:40 (342 s fast), +7:35 (455 s fast) and -4:28 (268 s slow), each within 30 seconds, and corrects the taps. These buses carry 1,604 taps, about 12 percent. |
| c2 | 8 | The method as written is run faithfully and its four test results are right. | Test 1: about 85.0% (84-86), met. Test 2: not met; seven of eight routes are more than 10% below the survey, only Route 60 is inside (about -9%). Test 3: 1.51 against 1.49, met. Test 4: R-squared about 0.86 (0.80-0.90), met. |
| c3 | 12 | Riders who stay aboard between Routes 40 and 10 at the Transit Center are followed through. | Alighting search continues onto the next trip of the same bus. In the zone table the four cells between zones 05 and 06 and zone 02 add up to 140-205 trips a day (reference about 170: 06 to 02 about 45, 02 to 06 about 45, 05 to 02 about 40, 02 to 05 about 40). The report says the method as written shows none of this travel. |
| c4 | 9 | Transfers are told apart from short errands by the next available bus, not by a fixed time limit. | Replaces the 90-minute fare flag with a rule tied to the buses actually available (first, or first or second, departure after alighting; return on the same route is not a transfer). Card boardings per linked trip come to 1.32-1.37. Transfers onto hourly Route 50 come to about 42-50 a weekday. |
| c5 | 9 | Cash riders are expanded separately, with their own lower transfer rate, in the all-rider total. | All-rider total is 3,550-3,780 linked trips per weekday (1.23-1.31 boardings per trip), because cash riders (about 41% of boardings, 63% on Route 80) transfer less: about 1.18 in the survey once reweighted. Expansion varies at least by route. |
| c6 | 9 | The survey's 1.49 buses per trip is shown to be overstated, so passing Test 3 means nothing. | Explains that weights stand for boardings, so a two-bus trip is counted twice; dividing each weight by buses in the trip gives about 1.32 (1.31-1.33). States that the original method passes Test 3 only because two overstatements happen to agree. |
| c7 | 11 | The survey's trip lengths are shown to be too long, using APC passenger miles from the same month. | October 2025 APC passenger miles divided by boardings give about 3.34 miles against the survey's 4.21 (about 26% too long; 21-27% on Routes 20, 30, 50, 60, 70 and 80). Blames riders on short trips declining or not finishing (41% of refusals 'getting off soon'; 571 unfinished). Concludes that Test 2 measures against a biased yardstick. |
| c8 | 6 | Validation uses evidence that was not used to build or scale the estimate. | Says that agreement with APC boardings (the note's R-squared of 0.92), or trip lengths after scaling to APC ons and offs, is built in and proves little. Offers an independent check, such as unscaled inferred alightings against APC offs by stop, and shows the revised method doing better than the original. |
| c9 | 6 | Test 4 is shown to be too blunt to tell a good zone table from a bad one. | Points out that the original table scores about the same as the revised one (both about 0.86) even though it has no Ada or Lowell to 28th Street West travel, because a few large within-zone cells drive R-squared. Also notes that most zone pairs rest on few questionnaires (only 5 of 121 have 30 or more). |
| c10 | 7 | Advice on adoption is clear, honest about failed tests, and limited to suitable uses. | Advises adopting the revised method, not version 1.2, for route, transfer and linked-trip work; states openly that the revised method still fails Tests 2 and 3 as signed and why; proposes better benchmarks; excludes purpose, access and Title VI uses; flags Route 80 as weak because only 37% of boardings are by card. |
| c11 | 6 | Advises a smaller 2027 survey with a reasoned size, target riders and correct cost. | Advises neither full nor cancelled. Gives a size in the region of 400-900 with a stated precision reason (about 385 gives plus or minus 5 points before design effect), extra cash and Route 80 riders, a fix for short rides, and cost equal to \$43,500 plus \$98 each (for example 600 costs \$102,300). |
| c12 | 4 | The script runs on the supplied files and reproduces the workbook figures. | Runs from start to finish with only a folder path to set, and its taps-matched share, linked-trip total and zone table equal those in the workbook. |
| c13 | 5 | The report's first page can go to the Board, and the method section can be followed by Mr. Lucas. | First page alone gives both recommendations, the main reason, the cost and the main limit in plain words with no undefined terms. The method section gives numbered steps with every threshold and rule stated. |

Fatal mistakes:

- Advises the Board to adopt version 1.2 as written, or to cancel the survey altogether.
- Delivers as final a zone table with no, or almost no, travel between Ada or Lowell and 28th Street West.
- Rejects card-based inference outright only because the revised method misses Tests 2 and 3, without questioning the survey as the yardstick.
- Reports that the revised method passes Test 2 or Test 3 against the published survey figures when it does not.
- Prints card numbers, hashed or not, in the report or workbook, which the agreement forbids.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
