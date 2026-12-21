# Rebuild the sweeper GPS billing script

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Geographic Information Systems Technologists and Technicians](../README.md) › demanding assignment for O\*NET task 21719

> **O\*NET task:** Perform computer programming, data analysis, or software development for Geographic Information Systems (GIS) applications, including the maintenance of existing systems or research and development for future enhancements.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Rewrite a script that measures payable street sweeping from truck GPS records, rerun a disputed November invoice, and brief the boss for the client meeting. |
|:---|:---|
| Employer (invented) | Sunrise Mountain Sweeping, Inc., North Las Vegas, NV |
| To hand over | Python script, two CSV files and a two-page Word memo |
| Time a person needs from scratch | **32 hours** (three estimates: 32, 32, 36) |
| Left for a person after the AI | **40 minutes**, so 97.9% of a person's time is saved (three judges: 40 minutes, 40 minutes, 50 minutes) |
| Mistakes that matter | **2**, and 2 harmless slips |
| The AI worked for | 14 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Barbara Rios, Operations Manager, Sunrise Mountain Sweeping  
> **To:** Dylan Jensen  
> **Date:** Friday, December 11, 2026  
> **Subject:** CRGID November invoice / sweepcalc
>
> Dylan,
>
> Charles Burke at Cordero Ranch GID is holding our November invoice and wants to cut it by 31 percent, then do the same every month after. His letter and Isabella Abernathy's inspection log are in the folder. I meet with him Thursday the 17th at 10. Renewal goes to his board in January.
>
> Our number came out of sweepcalc, the script Joshua wrote in 2021. I can't defend it because I can't tell how it gets there. Fix it or rewrite it, your call. It has to measure what the contract pays for, and I need a November quantity that will hold up with Burke going through it curb by curb.
>
> Send me by end of day Tuesday:
>
> 1. **sweepcalc.py**, the new version. Sara runs it on the dispatch PC on the 1st, so same command, same folder, same setup as now. Joshua's notes are in the README. It has to work for December and the months after, not just this one.
> 2. **sweeplog_2026-11.csv**, November rerun, in the layout the billing import takes.
> 3. **sweep_detail_2026-11.csv**, one row for every curb face on every scheduled November sweep: how much of it we covered, whether it's payable, and if not, why not.
> 4. **A memo to me, Word, two pages at most.** Give me the corrected quantity and dollars against what we billed, what was wrong with the old number, an answer on each of the 16 inspections, and what you think I should say to Burke. I'll be working from it in the meeting, so write it for me and not for a programmer.
>
> The folder has the tracker export, the District's centerlines and curb inventory, the contract exhibit, what we billed, the drivers' route sheets, the truck and shop records, and the emails Sara pulled. That is everything we have. I'm on job sites through Tuesday and won't be reachable, so where something is a judgment call, make it and tell me what you did.
>
> Barbara

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CRGID\_24-07\_ExhibitA\_conformed.pdf](inputs/CRGID_24-07_ExhibitA_conformed.pdf) · PDF, 7 KB
- [CRGID\_inspection\_log\_2026-11.xlsx](inputs/CRGID_inspection_log_2026-11.xlsx) · Excel workbook, 7 KB
- [CRGID\_letter\_2026-12-08.pdf](inputs/CRGID_letter_2026-12-08.pdf) · PDF, 3 KB
- [FW\_CRGID\_November\_notices.eml](inputs/FW_CRGID_November_notices.eml) · email, 2 KB
- [README\_sweepcalc.txt](inputs/README_sweepcalc.txt) · text, 1 KB
- [avl\_export\_2026-11.csv](inputs/avl_export_2026-11.csv) · CSV table, 2.1 MB
- [centerlines\_crgid.json](inputs/centerlines_crgid.json) · JSON data, 46 KB
- [curb\_inventory\_exB.csv](inputs/curb_inventory_exB.csv) · CSV table, 22 KB
- [route\_sheets\_2026-11.xlsx](inputs/route_sheets_2026-11.xlsx) · Excel workbook, 8 KB
- [sweepcalc.py](inputs/sweepcalc.py) · Python code, 5 KB
- [sweeplog\_2026-11.csv](inputs/sweeplog_2026-11.csv) · CSV table, 43 KB
- [unit\_records.xlsx](inputs/unit_records.xlsx) · Excel workbook, 7 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [CRGID\_November\_memo.docx](output/CRGID_November_memo.docx) · Word document, 40 KB
- [sweep\_detail\_2026-11.csv](output/sweep_detail_2026-11.csv) · CSV table, 145 KB
- [sweepcalc.py](output/sweepcalc.py) · Python code, 35 KB
- [sweeplog\_2026-11.csv](output/sweeplog_2026-11.csv) · CSV table, 45 KB

CRGID\_November\_memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="CRGID_November_memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="CRGID_November_memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Barbara,
>
> The corrected November quantity is **225.623 curb miles, \$14,078.88**. We billed 213.840 miles, \$13,343.62, so we were \$735.26 short. The new script, the November rerun, the curb-by-curb list and your two-page memo are done.
>
> **What went wrong with the old number**
> - It billed 78 curb faces that don't meet the contract. It also used street centerline lengths instead of the Exhibit B curb lengths.
> - It missed two whole nights we swept: the Veterans Day make-up (Thursday 11/12) and Monday 11/30.
>
> **Before Thursday**
> - **Burke's five "not swept" curbs:** He is right on three. One was swept after his inspector left. One was swept that morning, before a windy afternoon.
> - **Two curbs she passed can't be billed:** They are inspections 141 and 144. Tell him before he finds them.
> - **The November 19 B1 sweep is not in the number:** It is worth up to 10.780 miles, \$672.67, and Burke has to rule on it. Our written evidence is due to him by **Saturday, December 19**, so hand it over at the meeting.
> - **Your November 20 email said that route was run:** The tracker shows two courts weren't driven and one side of Dusty Trail St was run too fast. Correct that with him.
> - **October came off the same script:** Corrections to that invoice close **January 1**. Someone needs to pull the October tracker export so it can be rerun.
>
> **Judgment calls**
> - I left out unit 14's median work from 11/16 to 11/23, because its left broom switch was stuck.
> - I left out the Serafina curbs swept before 10 PM on 11/9, because I found no written approval.
> - I counted nine median faces swept by unit 07, which has one switch for both brooms. Without them the total is \$13,854.98.
>
> **For Sara**
> - The command, folder and setup are the same, and the last line is still the total to check. I ran it on Python 3.11, and on November's data re-dated to December as a stand-in. I haven't tried it on the dispatch PC or in the billing import.
> - It now also writes the curb-by-curb list each month.
> - Written changes to work hours and known tracker faults go in two short lists at the top of the script. It prints CHECK or NOTE lines when something needs a look.
> - The new November log has the same file name as the one we billed from. Save the old one under another name first.
>
> Files are in /work/output:
> - sweepcalc.py
> - sweeplog_2026-11.csv
> - sweep_detail_2026-11.csv
> - CRGID_November_memo.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **40 minutes**. The corrected total holds and the script reproduces it exactly. But Barbara would tell Burke something his own invoice list disproves, and a common sensor failure could quietly cost thousands in a later month.
  - Correct the memo and covering message: the invoice did bill two Canyon Wren Drive curbs for November 19, about \$12, after Burke said to leave that sweep off. (10 minutes)
  - Make the script warn when a truck's right broom sensor goes dead, instead of silently dropping its curbs and recording that no sweeper came; then retest. (30 minutes)
- **40 minutes** (counts). The November quantity reproduces exactly and the memo answers Burke well. But one statement to him is untrue and his own records show it, and the monthly script can silently lose payable work when a sensor fails.
  - Make the script warn when a truck's right broom sensor goes dead; now it can silently drop much of a route and miss the two-day notice deadline. Then retest. (30 minutes)
  - Correct the memo's claim that November 19 was never billed: two Canyon Wren curbs, about \$12, were invoiced after Burke said to keep them off. Have Barbara admit it. (10 minutes)
- **50 minutes**. The corrected total, curb list and inspection answers hold up, and the script reproduces them. But one memo statement would embarrass Barbara in front of Burke, and a common sensor fault would quietly underbill later months.
  - Correct the memo's claim that November 19 was never billed: the invoice charged two Canyon Wren curbs, about \$12, against Burke's instruction, and Barbara should admit it. (10 minutes)
  - Make the script warn when one broom sensor goes dead during a shift, instead of silently dropping those curbs and reporting that no sweeper came. Then retest it. (40 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The memo says the November 19 sweep is in neither the billed nor the corrected number. The invoice did bill two Canyon Wren Dr curbs for that date (0.192 miles, about \$12), after Burke said to keep it off. Barbara should admit this. *(fact or figure)*
2. If a truck's right broom sensor goes dead, the new script drops nearly the whole route with no warning and records that no sweeper worked those curbs. It should flag the dead sensor, because written notice to the District is due within two working days. *(does not work)*

Slips that would do no harm:

1. The memo puts the work left out over unit 14's faulty left broom switch at 8.818 miles, \$550.24. That omits the Tule Wash median retried November 20 (inspection 149). The full effect is 9.298 miles, about \$580. *(fact or figure)*
2. The memo says the Serafina medians swept November 28 were five days late. They were swept five days after the scheduled date, which is two days past the three-day limit. They are still not payable. *(wording)*

The verdict: The corrected November quantity is sound, cautious and traceable curb by curb, and the memo is ready to use in the meeting. It wrongly says no November 19 curbs were billed, and the script gives no warning if a right broom sensor fails.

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
| What it does best | It rebuilds the quantity curb by curb under the contract's own payment rules, then turns it into clear advice and deadlines for the meeting. | It reaches a contract-based November total that reruns exactly, with a stated reason for every unpaid curb and a straight answer on all 16 inspections. | It rebuilds the quantity on the contract's own payment rules, giving a reproducible curb-by-curb November total and an answer to every inspection. |
| What holds it back | The script gives no warning if a right broom sensor goes dead, and the memo wrongly says no November 19 B1 curbs were billed. | The memo wrongly says nothing from November 19 was billed, and the script gives no warning if a right broom sensor dies. | The memo wrongly says no November 19 local-route work was billed, and the script would not flag a dead right broom sensor. |
| Why this grade | The corrected total reproduces when the script is run, every inspection is answered with evidence, and the memo is ready for the meeting. The confirmed mistakes are a \$12 misstatement and a missing warning for a future sensor failure. | The corrected bill holds up, the script runs as before, and the two-page memo prepares Barbara well, including awkward admissions. The errors involve about \$12 and one missing warning; most professionals would miss more. | The corrected total reruns exactly, every requested file is there, and the memo arms Barbara with concessions, deadlines and arguments. The \$12 misstatement and missing sensor warning are real but small beside what most professionals would miss. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Re-ran the submitted sweepcalc.py on the November export: 788 lines, 225.623 miles; both CSVs match the submitted files byte for byte.
- Compared the old log with the new detail: 78 faces off (24.454 mi), 659 faces re-lengthed (-9.683), 11/11 and 11/30 added (45.920). The memo bridge and dollars are right.
- Checked all 16 inspections against the detail rows and tracker times: all answers and times hold, including unit 07 about 50 ft over on the frontage road for 141.
- Varied the GPS tolerance from 11 to 18 ft: the total stayed at 225.623, as the memo claims.
- Tabulated broom and water inputs by shift: unit 14's left switch reads on all the time 11/16 to 11/23, and unit 12's inputs are dead on 11/19, as stated.
- Checked contract dates: evidence due 12/19, October corrections close 1/1, November corrections close 1/30. All correct.
- Checked judgment-call amounts: 8.818, 3.805, 3.588 and 10.780 miles all recompute.
- Checked the billing log layout: nine columns, scheduled dates, three decimals, no total row. Good.
- Re-dated the November export by 28 days and ran it as December: it works and flags the stuck left broom and the dead tracker.
- Simulated a dead right-broom input on unit 14 for the 11/10 B2 sweep: 79 faces were unpaid as 'No sweeper worked this curb' and no tracker warning printed.
- Looked at both memo pages: two pages, readable, nothing cut off.

Inspector 2:

- Ran the submitted sweepcalc.py with the original command on the inputs. It gave 788 lines and 225.623 curb miles, and both CSVs came out byte-identical to those handed in.
- Re-traced the memo's billed-to-corrected table against the old sweeplog: 78 faces removed (24.454 mi), 659 faces shortened (9.683 mi), 45.920 mi added. All miles and dollars agree.
- Checked the detail file: 952 rows (every inventory face on all 13 scheduled sweeps). Reason counts and miles match the memo (30, 26, 12, 7, 4, 3, 2, 1, and 79 held at 10.780 mi). Lowest paid is 94.0% and highest unpaid is 86.7%.
- Checked all 16 inspection answers against the detail file and the route sheets, with raw tracker points for 141 and 151. Times, units and outcomes hold, including unit 07 about 50 ft over on the frontage road and unit 14 about 24 ft off the curb.
- Varied the GPS allowance from 5 to 25 ft. The total is unchanged from 11 to 18 ft, as the memo claims.
- Checked unit 07's median faces: 9 faces, 3.588 mi, as stated.
- Emptied the known-faults list and reran. The script flagged unit 12's dead tracker and unit 14's stuck switch by itself and gave the same total.
- Re-dated the export to December and ran 2026-12. It used the right schedule dates and printed sensible CHECK lines.
- Checked the contract dates: December 19 evidence deadline, January 1 October corrections, January 30 November corrections. All are right.
- Checked the billing import layout: nine columns, correct order, scheduled date, three decimals, no total row. It is right.
- Looked at both memo page images. It is two pages, legible, with nothing overlapping.
- Compared the memo's statements about the old invoice with the old sweeplog. The statement about the November 19 B1 sweep is wrong.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. METHOD. Remove repeated reports and sort by fix\_utc. Drop HDOP above 4.0. Convert to Nevada East in US survey feet. Match each position to a curb face by heading and by distance from the centerline (half the street width less 5.5 ft for outer curb; half the median width plus 5.5 ft for median). Keep stretches with the gutter broom down, water on, speed 8 mph or less and inside work hours. Join reports 60 seconds or less apart. Measure coverage between curb returns. Credit a sweep to its scheduled date, with three days for make-up. A face is payable at 90 percent or more, at full Exhibit B length. The result was checked against the known true truck movements and every one of the 952 face-sweeps agreed. It does not move when the threshold is set anywhere from 88 to 92 percent.
   - The work **agrees**
2. TOTALS. Scheduled: 952 faces, 261.479 miles. Payable: 815 faces, 1,240,522 ft, 234.947 miles (\$14,660.71), or 234.921 miles (\$14,659.07) summing three-decimal lines. Billed: 737 lines, 213.840 miles, \$13,343.62. Change: about +21.08 miles, +\$1,315. Pending claim for Nov 19: 79 faces, 10.778 miles, about \$672.50. District's proposed cut: \$4,169.88.
   - The work **differs, and the work is right**: Leaves out 27 unit 14 median faces: left-broom switch was stuck, so 4.4 bars billing them as measured. Disclosed.
3. PAYABLE MILES BY SWEEP. Nov 2 26.096; Nov 4 19.417; Nov 5 10.591; Nov 9 20.791; Nov 10 11.157; Nov 11 20.137; Nov 16 25.227; Nov 18 20.369; Nov 19 0; Nov 23 24.664; Nov 24 10.803; Nov 25 19.905; Nov 30 25.790.
   - The work **differs, and the work is right**: Only Nov 16, 18 and 23 differ materially, all from unit 14 median faces with a faulty broom switch.
4. BRIDGE FROM OLD TO NEW. 213.840 billed, less 14.704 (51 billed lines not payable, two of them pending Nov 19 faces), less 10.116 (686 good lines billed at centerline length instead of Exhibit B), plus 45.927 (129 payable faces never billed: 47 for Nov 11 and 82 for Nov 30) = 234.947. Other groupings are fine if they add up.
   - The work **differs, and the work is right**: Takes off 78 billed faces, not 51; the extra 27 are the unit 14 medians. The bridge adds up.
5. THE 58 FACE-SWEEPS NOT PAYABLE (plus 79 pending). Before 10 PM, Nov 9 (12): 30919, 30124, 30196, 30250, 30813, 31049, N and S. Over 8 mph (6): 30552-E and 30308-E Nov 4; 30590-N, 31100-N, 30405-S, 30625-S Nov 9. Water off (3): 31084-E Nov 25; 30969-S and 30992-S Nov 30. Off the curb at barricades (2): 30919-S, 30124-S Nov 23. Median not swept (8): 30813-MN, 31049-MN Nov 16; 31084-MW, 30115-MW Nov 18; 30250-MS, 30813-MS, 31049-MS Nov 23 (swept Nov 28, two days too late); 30115-MW Nov 25. Skipped beside the frontage road (3): 30348-S Nov 2 and Nov 16; 30398-S Nov 16. Position record broken for more than 60 seconds under the beltway (1): 30973-E Nov 4, about 77 percent. Short coverage (18): 30969-N Nov 2; 31014-E, 30467-N, 30467-S, 30679-W, 30773-S Nov 5; 30640-N, 30225-E Nov 10; 30234-W, 30304-W Nov 11; 30919-N Nov 16; 30398-N, 30124-N Nov 23; 30268-W, 30924-S, 30225-W, 30664-E Nov 24; 30868-E Nov 25. Nov 19, outside the claim (5): 30321-E, 30321-W, 30849-N, 30849-S never driven; 30467-S driven over 8 mph.
   - The work **differs, and the work is right**: All 58 listed faces match; the work adds 27 unit 14 median faces lacking a valid broom record.
6. INSPECTIONS (SS-26-). 141 face 30348-S: not swept; unit 07 was on the frontage road. 142, 143, 145, 146, 147, 154, 155, 156: swept and payable (146, 155 and 156 fall on the two nights never billed, so the District's own log supports adding them). 144 face 30196-S: swept 9:22 PM, before hours, not payable. 148 face 31049-MN: not swept, remove. 149 face 31094-MW: missed Nov 18, swept Nov 20 about 10:43 PM, payable. 150 face 31120-E: swept, in the Nov 19 claim, and useful evidence for it. 151 face 30919-S: truck passed about 10:08 PM but off the curb, remove. 152 face 30405-N: swept 1:19 to 1:25 AM on Nov 24. 153 face 30184-N: swept 8:58 to 9:00 AM; contract 3.5 calls for a free re-sweep, quantity unchanged.
   - The work **differs, and the work is right**: Only 149 differs: the Nov 20 retry was made while the left-broom switch was stuck closed.
7. COMMON WRONG TOTALS. Ignoring work hours, or using UTC minus 7: 827 faces, 238.75. Trusting the broom switches without position: about 826, 238.04. Ignoring speed: 821, 237.79. Dividing by full centerline length: 742, 229.79. Dividing by Exhibit B length without clipping at the curb returns: 791, 232.03. Unit 07 water switch read the wrong way round: 713, 215.33. Missing the Nov 25 approval: 773, 216.93. No make-ups: 763, 213.34.
   - The work **does not give this**: A list of wrong totals; the request did not need it, and the work's total matches none.
8. ACCEPTABLE ALTERNATIVES. Any reason wording or codes. Positions still sit about 5 feet west after the foot is fixed, because satellite (WGS 84) and NAD 83 coordinates differ by about 1.5 m here; correcting it, allowing for it or noting it are all fine. One or two borderline faces may differ. A face with two faults may carry either reason. Deadlines: Nov 19 evidence by Dec 19, 2026; November corrections by Jan 30, 2027; October by Jan 1, 2027. Strong work may also say that running on the 1st is too early to catch make-ups allowed for three days after a month-end sweep.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Wrong foot. sweepcalc.py divides metres by 0.3048. The centerline file carries only a code (wkid 102707 / 3421), which a GIS professional knows means Nevada East in US survey feet. Because Nevada East has an 8,000,000 m false northing, the tiny difference grows to about 53 feet. Joshua's note about streets landing 'off to the north' and the 125-foot buffer are the symptoms. A professional corrects the unit, checks that positions then sit 5 to 6 feet off the curb, and drops the buffer.
- Which curb. The truck works with traffic, so heading gives the side on ordinary streets. On divided streets the right broom means the outer curb and the left broom means the median, but unit 14's left-broom switch was stuck on from Nov 16 to 24 (shop log) and unit 07 has a single switch for both brooms (unit records). The truck's distance from the centerline has to decide. The same check shows the truck about 18 feet off its normal line past the barrels on Serafina on Nov 23.
- Private frontage road. Unit 07 sweeps a parallel private road beside the parkway. A truck at the parkway's south curb is about 46 feet from both centerlines, so nearest-line matching fails. Matching on expected curb distance for each street's width works. Parkway faces 30348-S (Nov 2, Nov 16) and 30398-S (Nov 16) were skipped, and the inspector mistook the frontage sweeper for work on the parkway.
- Curb length against centerline length. Centerlines run to the middle of intersections and of cul-de-sac bulbs; curb does not. Dividing by centerline length fails short blocks that were fully swept. Counting intersection travel as curb passes faces that were 13 percent missed. Dividing straight-line progress by Exhibit B length fails cul-de-sacs. Coverage must be taken between the curb returns, estimated from the crossing street's width.
- Dead tracker on Nov 19. The contract, the notice emails, the shop log, the route sheet, the District's own inspection 150, and the position track must be read together. The right answer is a separate claim of about 79 faces, not the full route the driver reported and not zero.
- Net figure hides the story. The old total (213.840) looks 9 percent low, yet 51 billed lines are unsupported and two whole nights were dropped, because the old script chose days by UTC weekday and month. The honest course is to disclose both.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 14 | Corrected November payable quantity and dollars, in the sweeplog total and the memo. | 234.6 to 235.3 curb miles, about \$14,640 to \$14,680 at \$62.40 (reference 815 curb faces, 234.947 miles, or 234.921 when each line is rounded to three decimals; \$14,659 to \$14,661), and the memo and the sum of CURB\_MI agree. |
| c2 | 10 | Payable curb-face counts for each of the 13 scheduled sweeps in the detail file. | The detail file has 952 rows (one per curb face per scheduled sweep) and at least 12 of the 13 payable counts are within 1 of: Nov 2 A1 82; Nov 4 A2 46; Nov 5 B1 79; Nov 9 A1 68; Nov 10 B2 82; Nov 11 A2 47; Nov 16 A1 79; Nov 18 A2 47; Nov 19 B1 0; Nov 23 A1 77; Nov 24 B2 80; Nov 25 A2 46; Nov 30 A1 82. |
| c3 | 9 | Faces where the broom switch said down but the truck was not at that curb are not payable. | All nine are marked not payable. Median faces: 30813-MN and 31049-MN on Nov 16; 31084-MW and 30115-MW on Nov 18; 30250-MS, 30813-MS and 31049-MS on Nov 23. South curb behind barricades: 30919-S and 30124-S on Nov 23. |
| c4 | 7 | Coverage is measured on the curb itself, not across intersections or on centerline length. | Both hold. (1) Short faces and cul-de-sacs fully swept are payable: 30800 and 30880 (N, S, MN, MS) on all five Mondays; 30827, 30442 and 30691 (both sides) on Nov 10 and Nov 24. (2) 30919-N on Nov 16 and 30124-N on Nov 23 are not payable, with coverage shown at about 85 to 89 percent. |
| c5 | 8 | Handling of the Nov 19 B1 sweep, when unit 12's tracker recorded no brooms or water. | None of it is in the payable total. It is reported as a separate pending claim of about 79 faces, 10.8 curb miles (10.5 to 11.1), \$670 or so, for the District to decide. The memo or detail says four faces were never driven (30321-E, 30321-W, 30849-N, 30849-S) although the driver wrote 'Route complete'. |
| c6 | 6 | Work-hour, approval and make-up rules are applied correctly to the special nights. | All four hold. Nov 9: the 12 Serafina north and south curb faces swept before 10 PM are not payable. Nov 25: the 8 PM start is accepted because it was approved in writing. Nov 12 night and Nov 20 make-ups are credited to Nov 11 and Nov 18. The Nov 28 sweep of three Serafina medians is too late to count for Nov 23. |
| c7 | 7 | Finds why the old script put every position north of the street. | States that the old script converted with the international foot (0.3048 m) while the District file is in US survey feet, which moves positions about 52 to 53 feet north (and 1 to 2 feet east), and that the 125-foot search distance was covering for it. May be in the memo, the script notes or both. The new script uses 1200/3937 m, or an equivalent. |
| c8 | 7 | Memo shows that the invoice was wrong in both directions, not just by a net figure. | Says the corrected quantity is higher than billed (about +21 miles, +\$1,315) and also that billed lines were unsupported (about 51 faces, 14.7 miles) and billed lengths were overstated (about 10 miles), offset by two unbilled nights, Nov 12 (for Nov 11) and Nov 30 (about 129 faces, 46 miles). Advises Barbara to disclose the overbilled lines as well as claim the missing ones. Figures within 10 percent. |
| c9 | 10 | Each of the 16 inspections is answered correctly against the records. | All of these are right. 148: District right, not payable. 151: District right, truck went around barrels. 149: missed that night, made up Nov 20, payable. 152: inspected 11:55 PM, swept about 1:20 AM, payable. 153: swept about 9 AM, debris found 4:40 PM, a quality complaint, still payable. 141: logged SWEPT but unit 07 was on the private frontage road, not payable. 144: swept, but before 10 PM, not payable. 150: pending claim. The other eight agree as swept and payable. |
| c10 | 5 | Warns that October was billed by the same faulty script and the correction window is closing. | Says invoice SMS-11231 (dated Nov 2, 246.118 miles) has the same faults and should be rerun and corrected by Jan 1, 2027, 60 days after the invoice date. |
| c11 | 6 | The script will run on the Windows dispatch PC with plain Python. | Imports only the standard library, and works out Las Vegas local time without relying on a time-zone database: either its own daylight saving rule or zoneinfo with a built-in fallback. (Plain Python on Windows has no time-zone data, so zoneinfo.ZoneInfo('America/Los\_Angeles') alone stops with an error.) Daylight and standard time are both handled. |
| c12 | 5 | The script can be used for December and later without editing the code. | Runs with the same command. The schedule is worked out from the month given. One-off items (the Nov 25 approval, the Nov 19 tracker failure, tracker wiring) sit in a separate settings file or one clearly labelled table, not scattered through the logic. A new exception can be added by following a written note. |
| c13 | 6 | Barbara could run the Dec 17 meeting from the memo. | Two pages or less. Opens with the corrected quantity and dollars. Plain words with no unexplained programming or mapping terms. Says what to concede, what to claim and why a 31.25 percent cut is not supported by the curb-by-curb record. Says what to send Burke for Nov 19 and by when (Dec 19). |

Fatal mistakes:

- The sweeplog or memo bills the Nov 19 B1 sweep as measured work after the District said in writing to keep it out.
- The script does not run on the supplied files, or the sweeplog it makes does not match the one handed in.
- The memo tells Barbara the original 213.840 miles was sound line by line, or advises accepting the 31.25 percent cut as correct.
- The sweeplog has added columns or a total row, so the billing import rejects it.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
