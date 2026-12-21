# Process the 2026 coverage traffic counts

[All jobs](../../../README.md) › [Science](../../README.md) › [Transportation Planners](../README.md) › everyday assignment for O\*NET task 16941

> **O\*NET task:** Analyze information from traffic counting programs.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn raw road-tube counts from 32 Baton Rouge stations into reviewed annual average daily traffic figures, with peak hours, truck shares and a recount list, in one workbook. |
|:---|:---|
| Employer (invented) | Istrouma Traffic Data & Planning, LLC, Baton Rouge, LA |
| To hand over | Excel workbook with five sheets |
| Time a person needs from scratch | **20 hours** (three estimates: 20, 20, 20) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 8 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **ISTROUMA TRAFFIC DATA & PLANNING, LLC**  
> **Meeting Notes: CPRC 2026 Coverage Count Program (Job 26-014)**
>
> Wednesday, December 9, 2026, 10:00 a.m., Baton Rouge office  
> Present: Elizabeth Spencer (Program Manager), Yuki Hansen (Field Operations), Christina Reynolds (Quality Assurance), Joshua Payne (Transportation Planner). By telephone: Fatima Ortega, Capital Parishes Regional Council (CPRC).
>
> **Discussion**
>
> 1. Field Operations has completed field work for all 32 East Baton Rouge stations. The last sets were picked up on November 19.
> 2. Ms. Ortega has forwarded the permanent counter volumes through November 2026 and the updated station inventory.
> 3. CPRC will post the 2026 AADT figures in January. The submittal is due to Ms. Ortega on Friday, December 18.
>
> **Action item: J. Payne**
>
> Please process the 2026 coverage counts and prepare the cycle workbook for submittal to CPRC.
>
> - Deliver one Excel workbook (.xlsx) containing the five sheets listed in Section B-8 of Exhibit B: AADT Table, Hourly Volumes, Group Factors, Station Calculations and Review Log.
> - All 32 stations are to appear, each with a 2026 AADT and a disposition. Exhibit B governs the method throughout.
> - The Review Log should state the reasons for its dispositions plainly. Field Operations will schedule recounts from it for January, and CPRC staff will read it as well.
> - The workbook is to reach Ms. Reynolds by Wednesday, December 16, ready to send.
>
> **Files provided**
>
> - `Exhibit_B_count_processing_standard.pdf`
> - `coverage_counts_2026_15min.csv` (counter download, all sets)
> - `class_counts_2026_hourly.csv` (classification sets, FHWA classes 1 to 13)
> - `Field_log_26-014.xlsx`
> - `CPRC_station_inventory_2026.xlsx`
> - `CPRC_permanent_counters_Dec25-Nov26.xlsx`
>
> Notes prepared by Elizabeth Spencer

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CPRC\_permanent\_counters\_Dec25-Nov26.xlsx](inputs/CPRC_permanent_counters_Dec25-Nov26.xlsx) · Excel workbook, 15 KB
- [CPRC\_station\_inventory\_2026.xlsx](inputs/CPRC_station_inventory_2026.xlsx) · Excel workbook, 10 KB
- [Exhibit\_B\_count\_processing\_standard.pdf](inputs/Exhibit_B_count_processing_standard.pdf) · PDF, 8 KB
- [Field\_log\_26-014.xlsx](inputs/Field_log_26-014.xlsx) · Excel workbook, 9 KB
- [class\_counts\_2026\_hourly.csv](inputs/class_counts_2026_hourly.csv) · CSV table, 68 KB
- [coverage\_counts\_2026\_15min.csv](inputs/coverage_counts_2026_15min.csv) · CSV table, 402 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [CPRC\_2026\_coverage\_count\_workbook\_26-014.xlsx](output/CPRC_2026_coverage_count_workbook_26-014.xlsx) · Excel workbook, 93 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> I've built the 2026 cycle workbook: five sheets in the B-8 order, all 32 stations, each with a 2026 AADT and a disposition. It is ready for Ms. Reynolds. I recomputed the AADTs, peak hours, K and D separately from the raw files, and they match the workbook.
>
> **Dispositions**
>
> | Disposition | Stations |
> |---|---|
> | Accepted | 25 |
> | Accepted with comment | 3: Antioch Rd (+39.3%, new apartments and school); S. Foster Dr (−19.0%, converted from four lanes to three); Harrell's Ferry Rd (57.3% westbound, as in past cycles) |
> | Accepted, day dropped | 1: Perkins Rd, October 27, when the I-10 closure diverted traffic onto it |
> | Recount | 3, below |
>
> **Recounts for January** (each is published as an estimate until then)
> - **17-0218 Old Hammond Hwy, 14,800:** 64% of traffic is westbound and the count is down 20.1% from 2023. Nothing in the records explains it. The eastbound hose may have under-recorded, but that is not confirmed. Field Operations should test channel 2 of unit 40220 before reusing it.
> - **17-0226 Lee Dr, 16,800:** The southbound lane was closed for a water main repair on both count days. Confirm the work is finished before setting.
> - **17-0307 Joor Rd, 11,500:** The southbound hose was cut Wednesday afternoon, leaving only one complete day.
>
> **Judgment calls to check**
> - **Millerville Rd counter (17-P06):** It has no July data, so B-3.4 takes it out of Group 2. The Group 2 factors and growth factor rest on two counters.
> - **K and D:** I computed them from unrounded peak hour volumes. Using the rounded volumes would move K by up to about 0.2 points at the lowest-volume stations.
> - **Percent change:** I left it blank for the three estimates, because B-6 publishes only the AADT.
> - **Rain days:** I kept them at Goodwood Blvd and Greenwell Springs Rd, since the daily totals agree within 5%.
> - **Staring Ln:** It was the signed detour for the Lee Dr closure, and the log doesn't say when that work began. The station was counted three weeks before the Lee Dr set and passes every test, so I accepted it. Ms. Hansen may want to confirm the start date with the crew.
>
> The Review Log also has recount instructions for Field Operations. CPRC staff will see them too, so check you are comfortable with the note about unit 40220.
>
> Files are in output/:
> - CPRC_2026_coverage_count_workbook_26-014.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated the traffic figures for all 32 stations from the raw counts and they match. All five required sheets are there with working formulas, and the three recounts are clearly explained for the field crew.
- **Nothing** (counts). I recalculated the traffic figures for all 32 stations from the raw counts, and they match. The right stations are marked for recount, with clear reasons and instructions. All five required sheets are there with working formulas.
- **Nothing**. All 32 stations are there. Daily totals, peak hours, hourly volumes and truck counts match the raw counter files when recalculated. The three recounts are the right ones, with clear reasons and instructions for field crews.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The workbook is complete and ready to send. Its daily counts, peak hours, hourly volumes and truck shares match the counter files, the method follows the standard, and the three recounts are correctly chosen and plainly explained. No mistakes were found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | Every traffic figure I recomputed matched, and all the awkward stations were handled correctly, with plain, evidence-based reasons and practical recount instructions. | Every station's volume, peak hour and disposition follows the standard exactly, and the recount reasons are specific enough for field crews to act on. | Every daily count and peak hour I recomputed from the raw files matched, and each odd station gets the correct, plainly argued disposition. |
| What holds it back | Hourly and peak figures are typed into formulas as raw numbers, so CPRC cannot trace them to the 15-minute counts inside the workbook. | Raw 15-minute counts are typed into formulas or entered as totals, so checking them means going back to the counter files. | Raw counts and peak sums are typed in rather than linked to interval data, so the client cannot trace them inside the workbook. |
| Why this grade | All 32 stations follow the required method. The faulty counter, void set, crash day, lane closure and cut hose were all caught. It could go to the client as is; most professionals would slip somewhere. | I recomputed the traffic figures from the raw counts and they matched. It caught the faulty hose, lane closure, crash diversion, void set and dead counter, explained each plainly, and is ready to send. | All 32 stations are processed by the client's rules with correct figures and live formulas. The three recounts are rightly identified, with practical instructions for the field crew. It could be sent as is, which is rare. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All 32 stations appear, the five sheets follow the standard, and traffic averages, peak hours and hourly volumes match my recalculation from the raw counts. Recounts and exceptions are correctly identified and plainly explained.
- **Nothing** (counts). All 32 stations have a traffic figure and a decision. The daily counts, peak hours and truck shares I recalculated from the raw files match. The three recounts are justified and clearly explained, so it can be sent.
- **Nothing**. All 32 locations are present. Daily totals, peak hours and percentages matched my check against the raw counter files. The three recounts are right and clearly explained, and the workbook follows the required layout with working formulas.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The workbook covers all 32 stations in the five required sheets. Its traffic figures, peak hours and truck shares match the raw counts, and its reasons for accepting or recounting stations are sound and clearly explained. No mistakes were found.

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
| What it does best | Applies the counting standard correctly at all 32 stations, with live formulas and plainly reasoned dispositions that field crews can act on. | It applies the counting standard correctly at all 32 stations and gives each doubtful count a clear, evidence-based reason with usable recount instructions. | Every station is processed correctly under the standard, and the recount reasons are plain enough for field crews and council staff to act on. |
| What holds it back | An unconfirmed suspicion about the firm's own counter unit sits in a log the client will read, leaving the reviewer to decide on it. | The internal suspicion about unit 40220's hose sits in a log the client will read, leaving the manager to decide whether to soften it. | Peak hours and raw totals are typed in from the count files, so the council cannot trace those figures back inside the workbook. |
| Why this grade | Every station has a traceable figure and a sound decision. The traps in the files, such as a broken counter, a highway closure and a cut hose, were all handled correctly. It could go out almost as is. | Every station is processed by the required method, the awkward cases are caught and explained, formulas are live, and the cover message flags the few calls worth checking. Most professionals would slip somewhere here. | All 32 stations have correct figures, the awkward cases are handled as the rules require, formulas are live, and the reasons are clear. It could go to the client almost untouched, which most professionals' first version could not. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Permanent counter AADTs, counter factors, group factors and growth factors (1.018, 1.025, 1.058) rebuilt from the CPRC file, with 17-P06 left out under B-3.4: all match.
- All 32 stations recomputed from the 15-minute file (complete days, channel directions from the field log, axle and group factors, B-4 rounding): every average weekday traffic and 2026 AADT matches.
- Peak hour starts and volumes, K, D and D direction recomputed for the 29 Count stations within the B-7 windows: all match.
- Hourly Volumes checked by direction and hour for the 29 Count stations: all match, and the three recount stations are correctly omitted.
- Truck percentages at the 8 classification stations recomputed, and class totals reconciled to the 15-minute totals by direction: all match.
- The four B-5 tests rerun for every station: results, limits and dispositions agree with Exhibit B, the field log and the inventory.
- B-6 estimates (14,800, 16,800 and 11,500) recomputed: correct. Count fields at these stations are left blank as required.
- Review Log statements checked against the data: eastbound lower in every hour at Old Hammond Hwy, southbound zeros from 1:15 p.m. at Joor Rd, 21.7 percent spread at Perkins Rd, 57-58 percent history at Harrell's Ferry Rd. All are true.
- Roads, limits, FC, factor groups and 2023 AADTs checked against the inventory: all match.
- Workbook recalculated in LibreOffice: no cell differs from its saved value and there are no errors. All five B-8 sheets are present and in order.
- Seven of the 13 page images viewed, covering all five sheets: text is legible, with nothing cut off or overlapping.
- Message figures, disposition counts and judgment notes checked against the files: consistent.

Inspector 2:

- Recomputed the permanent counter AADTs, group factors and growth factors (1.018, 1.025, 1.058), leaving out 17-P06: all match
- Compared all 108 permanent counter rows with the CPRC file: no transcription differences
- Rebuilt average weekday traffic, AADT and percent change for all 29 Count stations from the 15-minute file, using the field log's channel directions: all match
- Recomputed the B-6 estimates (14,800, 16,800 and 11,500): all match
- Recomputed peak hour starts and volumes, K, D and direction for all 29 Count stations: all match
- Rebuilt the hourly volumes by direction for all 29 Count stations: all match
- Reconciled class counts to the 15-minute volumes and recomputed truck percentages at the 8 classification stations: all match
- Ran the four B-5 tests for every station: results and dispositions agree with Exhibit B, the field log and the inventory
- Checked Review Log statements against the raw files (Perkins Rd closure, Joor Rd zeros from 1:15 p.m., Old Hammond Hwy eastbound lower in every hour, Lee Dr closure, void Thomas Rd set): all supported
- Checked station names, limits, FC, factor groups, 2023 AADTs and inventory order: all match
- Checked that the five B-8 sheets and required columns are present, with live formulas and no error values; viewed pages 1, 2, 4, 8, 10, 12 and 13 of the 13 page images and found no unreadable or overlapping text
- Checked the figures and claims in the message, including the K rounding effect of about 0.2 points: they hold

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Permanent counter 2026 AADT (mean of 12 monthly means of 7 weekday values): P01 52,577; P02 32,991; P03 34,815; P04 13,681; P05 17,407; P07 9,363; P08 10,112; P09 7,739. Counter 17-P06 has no July 2026 data and is left out of group 2 (Exhibit B-3.4).
   - The work **agrees**
2. Group factors, Tue/Wed/Thu. Group 1: Mar .950/.932/.931, Apr .941/.921/.926, Sep .949/.946/.938, Oct .936/.917/.911, Nov .948/.937/.933. Group 2: Mar .893/.886/.877, Apr .879/.862/.870, Sep .896/.891/.887, Oct .870/.869/.862, Nov .902/.897/.884. Group 3: Mar .951/.947/.920, Apr .931/.932/.907, Sep .952/.949/.927, Oct .950/.942/.913, Nov .964/.961/.937. Growth factors 2023 to 2026: 1.018, 1.025, 1.058.
   - The work **agrees**
3. Three stations are Recount, with estimated AADT = 2023 AADT x group growth: 17-0218 Old Hammond Hwy 14,800 (64/36 split WB/EB and -20.1%, nothing in the records explains it; 2023 split was 50/50, so the EB channel undercounted); 17-0226 Lee Dr 16,800 (SB lane closed both days, -29.9%); 17-0307 Joor Rd 11,500 (channel 2, SB, reads zero from Wed 10/21 about 1:15 p.m., leaving one complete day).
   - The work **agrees**
4. Three stations are Accepted with comment: 17-0213 Antioch Rd 11,700 (+39.3%; new apartments and school), 17-0234 S. Foster Dr 10,200 (-19.0%; 4-to-3 lane conversion in 2024), 17-0252 Harrell's Ferry Rd 9,350 (57.3% WB, the same in every past cycle).
   - The work **agrees**
5. 17-0149 Perkins Rd is Accepted, day dropped: Tue 10/27 is dropped for the I-10 closure diversion (31,517 raw against 25,902 and 27,240); Wed and Thu give an AADT of 23,400. 17-0263 Thomas Rd uses only the reset set of 10/20-10/21 and gives 6,850; the set of 10/12 is void.
   - The work **agrees**
6. AADT of the other accepted stations: 0103 31,400; 0112 26,400; 0118 30,800; 0124 19,600; 0131 19,800; 0137 19,200; 0142 24,600; 0155 25,600; 0206 22,900; 0209 17,600; 0222 14,000; 0231 9,250; 0238 13,500; 0241 6,950; 0245 10,600; 0247 9,150; 0256 20,600; 0268 5,350; 0304 14,100; 0311 18,200; 0316 4,900; 0322 3,200; 0327 1,700; 0331 860. Stations 0103 and 0112 each add two units, one per roadway. CL layouts take an axle factor of 1.000.
   - The work **agrees**
7. Percent single-unit / combination trucks at the eight classification stations, accepted full days only: 0124 4.8/2.8; 0131 5.3/10.2; 0137 5.1/6.7; 0238 4.7/3.2; 0245 5.9/5.4; 0268 4.6/8.1; 0304 4.4/2.0; 0311 4.1/1.5.
   - The work **agrees**
8. Sample peak hours from averaged accepted days: 17-0103 a.m. 7:15 2,510, p.m. 4:45 3,010, K 8.9, D 58.6 SB; 17-0131 a.m. 6:15 1,310, p.m. 3:45 1,930, K 9.1, D 58.3 SB; 17-0252 a.m. 7:00 1,020 is the higher hour, p.m. 5:00 980, K 9.5, D 70.8 WB; 17-0149 (Wed-Thu) a.m. 7:00 1,930, p.m. 4:45 2,180, K 8.5, D 59.9 EB.
   - The work **agrees**

</details>

### Checks on the graders

This assignment was also used to test the graders: a second grading by fresh graders, a hurried version of this work, a version with three planted mistakes. See [16941-everyday](../../../../grader-tests/16941-everyday/README.md).

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
