# Write the on-board survey processing program

[All jobs](../../../README.md) › [Science](../../README.md) › [Social Science Research Assistants](../README.md) › demanding assignment for O\*NET task 12963

> **O\*NET task:** Design and create special programs for tasks such as statistical analysis and data entry and cleaning.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write a reusable Python program that cleans a bus rider survey, weights it to boardings and produces a route table with margins, plus a short note. |
|:---|:---|
| Employer (invented) | Rillito Field Research, Tucson, AZ |
| To hand over | Python program with any settings file, two CSV files, an Excel route table and a two-page Word note |
| Time a person needs from scratch | **38 hours** (three estimates: 36, 38, 40) |
| Left for a person after the AI | **40 minutes**, so 98.2% of a person's time is saved (three judges: 40 minutes, 40 minutes, 40 minutes) |
| Mistakes that matter | **1**, and 1 harmless slip |
| The AI worked for | 13 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Carolyn Yang, Service Planning, Cienega Valley Transit  
> **To:** Latoya Jones <ljones@rillitofieldresearch.com>  
> **Cc:** Ruben Nunez <rnunez@rillitofieldresearch.com>  
> **Date:** Monday, March 9, 2026  
> **Subject:** Processing program for the on-board survey
>
> Latoya,
>
> Ruben says you will be writing the processing program in our contract. It should turn the raw on-board survey export into our weekday route table. I will use it for the fall 2025 survey now and run it myself on the April 2026 survey, which will come with the same file layouts but new names, dates and counts.
>
> In one run, the program should:
>
> 1. Read the export, the run log and the boardings file, set aside records we can't use and take out duplicates.
> 2. Give every usable record an expansion weight, following our specification (SP-014).
> 3. Make the route table in the 2022 layout: minority, low-income, no vehicle, and two or more CVT buses, each with its 90 percent margin. I need one line per route and a system line, plus the number of one-way trips on an average weekday.
> 4. Add a column that says whether each route's low-income share is above the system's. Margaret OBrien, our director, will use it to choose which routes get outreach before the July fare change. If the survey can't settle it for a route, the column should say that.
>
> Our planning computers run Windows with Python 3.11, pandas, numpy and openpyxl. I can't install anything else. I can type a command and edit a settings file, but I don't read code.
>
> Please send me, by Friday, March 20:
>
> - the program (.py), with a settings file if it needs one
> - its output from the fall files:
>   - the cleaned records with their weights (.csv)
>   - a list of every record set aside or changed, with the reason (.csv)
>   - the route table (.xlsx)
> - a note of no more than two pages (.docx) that tells me how to run it, what you decided where our documents left you a choice, and what Margaret should know before she uses the fall table
>
> I am out of the office until the 20th, so make the calls you need to make and tell me about them in the note.
>
> Attached:
>
> - CVT_OB_export_fall2025.csv
> - run_log_fall2025.xlsx
> - CVT_boardings_fall2025.xlsx
> - CVT_SP-014_expansion_specification.docx
> - CVT_OB_codebook_2025-26.docx
> - field_memo_25-117.pdf
> - route_table_fall2022.xlsx
>
> Thank you,  
> Carolyn

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CVT\_OB\_codebook\_2025-26.docx](inputs/CVT_OB_codebook_2025-26.docx) · Word document, 38 KB
- [CVT\_OB\_export\_fall2025.csv](inputs/CVT_OB_export_fall2025.csv) · CSV table, 310 KB
- [CVT\_SP-014\_expansion\_specification.docx](inputs/CVT_SP-014_expansion_specification.docx) · Word document, 37 KB
- [CVT\_boardings\_fall2025.xlsx](inputs/CVT_boardings_fall2025.xlsx) · Excel workbook, 7 KB
- [field\_memo\_25-117.pdf](inputs/field_memo_25-117.pdf) · PDF, 3 KB
- [route\_table\_fall2022.xlsx](inputs/route_table_fall2022.xlsx) · Excel workbook, 6 KB
- [run\_log\_fall2025.xlsx](inputs/run_log_fall2025.xlsx) · Excel workbook, 32 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [clean\_records\_fall2025.csv](output/clean_records_fall2025.csv) · CSV table, 530 KB
- [cvt\_onboard\_survey.py](output/cvt_onboard_survey.py) · Python code, 58 KB
- [note\_to\_Carolyn\_fall2025.docx](output/note_to_Carolyn_fall2025.docx) · Word document, 39 KB
- [route\_table\_fall2025.xlsx](output/route_table_fall2025.xlsx) · Excel workbook, 16 KB
- [set\_aside\_or\_changed\_fall2025.csv](output/set_aside_or_changed_fall2025.csv) · CSV table, 193 KB
- [settings\_fall2025.ini](output/settings_fall2025.ini) · INI file, 2 KB

note\_to\_Carolyn\_fall2025.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="note_to_Carolyn_fall2025.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="note_to_Carolyn_fall2025.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Carolyn,
>
> The program, its settings file, the fall output and a two-page note are ready. I ran the program on Python 3.11 with the fall files. A mock April set made from the fall records gave the same table. I could not test it on Windows, so please try the fall run before April arrives.
>
> **Low-income share compared with the system's 51.3 percent**
>
> | Answer | Routes |
> |---|---|
> | Yes, above | 2, 8, 11 |
> | No, below | 19 |
> | Survey can't settle it | 4, 6, 14, 17, 25 |
> | Not surveyed | 22 |
>
> Of 2,336 records, 2,051 are usable. They expand to 14,640 weekday boardings and about 11,060 one-way trips.
>
> **What Margaret should know first**
> - "Can't settle it" does not mean "not low-income." Routes 14 and 25 both came out above the system, but not by enough to be sure.
> - Route 14 rests on 26 riders from one bus on one afternoon and evening. Please don't quote its line.
> - The margins are wider than in 2022 because they allow for riders on the same bus being alike. The two years' margins can't be compared.
>
> **Calls I made that you may want to change**
> - **November 11:** I set these 101 records aside because CVT ran Saturday service that day. SP-014 read literally would keep them. Keeping them changes none of the answers above.
> - **Largest factor:** Route 14 can't meet both the factor limit and its boardings total. I kept the total, so its factor is 3.3 times the average instead of 3.0.
> - **System share:** I compared routes with your system line, which counts one-way trips. Counted per boarding, Route 11 would become "can't settle it" and Route 17 "no, below."
>
> The note covers the other choices and the steps for running April. For firmer answers from April, ask Ruben before the sample is drawn to put more buses on Routes 4, 6, 14, 17 and 25.
>
> Files are in output/:
> - cvt_onboard_survey.py
> - settings_fall2025.ini
> - clean_records_fall2025.csv
> - set_aside_or_changed_fall2025.csv
> - route_table_fall2025.xlsx
> - note_to_Carolyn_fall2025.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **40 minutes**. The program runs, reproduces its files and is clearly explained. But the column the director will use compares two differently counted shares, so Route 11 is wrongly called above the system and Route 17 wrongly left unsettled.
  - Make the program compare each route with the system share counted per boarding (57.1%), rerun it, and correct the answers for Routes 11 and 17 in the table, note and message. (40 minutes)
- **40 minutes** (counts). The program runs and the records, weights and table are sound. But the column the director will use compares unlike percentages, giving Route 11 a firm yes and Route 17 an unsettled answer that a fair comparison reverses.
  - Make the program's above-the-system column compare routes with the per-boarding system share (57.1%), rerun it, and correct Routes 11 and 17 in the table, note and message. (40 minutes)
- **40 minutes**. The program runs and its tables and cautions are sound. But the column the director will act on compares routes with a system figure counted differently, which gives Routes 11 and 17 the wrong answer.
  - Compare each route with the system share counted per boarding (57.1%), rerun, and correct the answers for Routes 11 and 17 in the program, table, note and message. (40 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The "above the system's?" column compares route shares counted per boarding with a system share counted per one-way trip (51.3%). Like for like (57.1%), Route 11 is unsettled, not "Yes, above", and Route 17 is below. The note mentions this only as an option. *(reasoning or advice)*

Slips that would do no harm:

1. Riders who reported another CVT bus but answered "don't know" to the other bus question are left blank on "two or more CVT buses". Ten certain yeses are dropped without being disclosed, lowering some figures by up to 0.5 point. *(fact or figure)*

The verdict: The program runs cleanly, reproduces its files, and handles clocks, duplicates, weights and margins soundly, with a clear note. But the column the director will use mixes two ways of counting riders, so it calls Route 11 above the system when the survey cannot settle it.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | better | better |
| What it does best | It catches the traps in the data, including fast tablet clocks, stale route picks and riders clustered on buses, so the margins are honest. | It catches the hidden traps, such as tablet clocks an hour off, stale routes and the holiday schedule, and sets margins by bus. | It catches the traps in the raw files, such as tablet clocks an hour ahead and Saturday service on November 11, and uses honest margins. |
| What holds it back | The outreach column compares per-boarding route shares with a per-trip system share, so Route 11 gets a firmer "yes" than it should. | The outreach column compares per-boarding route shares with a per-trip system share, so Route 11 reads as a firm yes when it is unsettled. | The low-income column compares per-boarding route shares with a per-trip system share, so Route 11 reads "Yes, above" when it is unsettled. |
| Why this grade | The program runs cleanly and reproduces its output, handling problems most analysts would miss. The questionable comparison affects two routes, but the note, message and workbook all show the alternative answers, so Carolyn can correct it easily. | The program reruns cleanly, reproduces its record files and handles data problems many professionals would miss. The comparison basis is debatable for two routes, but the note gives both answers, so the director can still decide sensibly. | The program runs and reproduces its files, and the note is plain and usable. The comparison basis is questionable for two routes, but the alternative answers are disclosed. Most professionals would miss more of the data problems. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Ran the program on the fall files: both .csv files are byte-identical to those handed in, and every cell of the route table matches.
- Tied interviews to trips by tablet and time, with Denver time 60 minutes ahead until Nov 2: all 2,326 field records fall in a logged trip, and counts match the log on 363 of 368 trips.
- Duplicates: 60 copies in 58 groups; where copies differ, the fuller later upload is kept. Repeat riders are correctly left in.
- Set-aside counts (6 test, 4 office tablet, 60 duplicate, 101 Nov 11, 114 before Q6) and 2,051 usable agree with the files and the note.
- Income bands by form version, midpoints, 150% poverty limits, minority rule, OPX exclusion and form 1.0 blanks checked against the codebook and SP-014: correct.
- Two-or-more-buses measure: 10 of the 34 records left blank had already reported another CVT bus (see mistake).
- Expansion: small-cell combining follows section 5, the cap is 3 x 7.138 = 21.414, weights sum to 14,640 and each route total is met. The Route 4 and Route 14 exceptions are disclosed.
- One-way trips: trip weights sum to 11,064, shown as 11,060.
- Margins: worked between assignments, with a separate margin for each route-minus-system difference. The yes / no / can't-settle answers follow from them.
- Note's claims checked: Route 6 range 13 to 80 percent, 2022-style margins would settle 6, 14, 17 and 25, 57.1% per boarding, 19% missing, 49% refusals. All hold.
- Re-ran with November 11 kept: no route answer changes and the system low-income share is 51.1%, as stated.
- Built my own mock April set (April dates, form 1.1 codes, new file names): the same table came out. Leaving the holiday date blank triggers a CHECK warning.
- Looked at both note pages and four of the eight workbook page images: readable, within two pages, consistent with the data.

Inspector 2:

- Re-ran the program on the fall inputs: both CSVs came out byte-identical and all four workbook sheets had identical values.
- Read the code against SP-014 and the codebook: periods, small-cell merging, 3.0x limit, route totals, low-income limits, income midpoints by form version, minority definition, Old Pueblo Express exclusion and one-way-trip weighting. All were followed or the departure is disclosed, except the item reported below.
- Trip matching with the one-hour Denver clock offset until November 2: all 2,326 field records fall on a logged trip, and 363 of 368 trips match the log's interview count.
- Duplicates: the same-tablet, same-start rule finds 60. A separate search for repeated answers under a different start time found no others.
- Set-aside counts add up: 101 + 114 + 60 + 10 = 285 = 2,336 - 2,051.
- Re-ran with November 11 kept: no route answer changes and the system low-income share is 51.1, as the note says.
- Checked the note's claims on Route 6 (13 to 80 percent between assignments) and on Routes 6, 14, 17 and 25 looking settled under 2022-style margins: both hold.
- Built my own mock April set (April dates, daylight time, form 1.1 codes, new file names): the program ran and gave the same table.
- Viewed both note pages and the route table, low-income test and first run-checks pages: readable, the note is within two pages, and the figures match the files.
- Riders who answered 'does not know' to one bus question: 10 of the 34 had already reported another CVT bus but are left blank on the two-or-more measure.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. KEY FIGURES (worked out by a reference program from the supplied files)<br>Export rows 2,336. Set aside 285: 6 TEST, 60 repeat uploads, 118 not through question 6, 4 with no trip (tablet T02, which stays in the office), 97 on November 11. Usable 2,051, from 44 assignments. Average factor 14,640 / 2,051 = 7.14, limit 21.4.
   - The work **agrees**
2. HOW INTERVIEWS ARE MATCHED. Same tablet and date, local start time between the trip's actual start and end. The 43 usable interviews that started in the few minutes before a trip belong to the trip about to leave, since the memo says riders waiting at the terminal were interviewed. Where the tablet's route or direction disagrees with the log (94 usable records, at the start of a trip), the log is right: the surveyor had not yet changed the setting. The period comes from the scheduled start.
   - The work **agrees**
3. ROUTE TABLE (percent). Order: usable records; boardings; minority; low-income; no vehicle; two or more CVT buses.<br>2: 242; 1,420; 67.2; 67.9; 46.2; 50.8<br>4: 338; 2,780; 52.8; 51.0; 32.7; 51.8<br>6: 343; 2,050; 61.5; 43.5; 37.3; 42.8<br>8: 242; 2,360; 86.7; 85.1; 51.7; 58.6<br>11: 284; 1,890; 80.6; 65.1; 45.4; 41.9<br>14: 26; 610; 39.1; 69.6; 57.7; 34.6 (one assignment, no valid margin)<br>17: 232; 1,640; 41.4; 42.1; 39.1; 44.0<br>19: 143; 880; 40.3; 23.5; 22.7; 19.4<br>25: 201; 1,010; 86.1; 64.4; 40.8; 40.5<br>System line, by one-way trip: 2,051; 14,640; 63.1; 52.1; 39.0; 28.4. One-way trips about 11,060.<br>System share by boarding, used for comparison only: minority 64.1; low-income 58.0; no vehicle 41.1; two or more buses 45.9.
   - The work **agrees**
4. LOW-INCOME MARGINS, 90 percent, in points. Three assignment-based methods: linearization / linearization after weighting cells / jackknife. System 6.1 / 3.4 / 4.8. Route 2: 3.7 / 2.7 / 4.3. Route 4: 13.3 / 12.6 / 15.4. Route 6: 13.4 / 11.2 / 14.2. Route 8: 5.3 / 3.6 / 5.1. Route 11: 7.6 / 7.3 / 10.4. Route 17: 9.1 / 8.8 / 13.1. Route 19: 7.1 / 6.3 / 12.3. Route 25: 14.2 / 8.8 / 13.6. Using t values in place of 1.645 makes route margins up to about 20 percent wider (more on Route 19), and is acceptable. For comparison, the simple formula gives 2.0 for the system, 4.9 for Route 4 and 4.8 for Route 6.
   - The work **differs, and the work is right**: Same assignment-based method; some route margins are wider from t values and a cautious floor. System margin matches at 6.1.
5. CALLS. Route share minus the boarding-based system share of 58.0, with the margin of that difference: Route 2 +9.9 (4 to 7), above. Route 8 +27.1 (4 to 7), above. Route 17 -16.0 (8 to 12), not above. Route 19 -34.5 (7 to 13), not above. Route 4 -7.0 (10 to 13), Route 11 +7.0 (7 to 10) and Route 25 +6.4 (9 to 14), cannot be settled. Route 6 -14.5 (10 to 13) is close enough that "not above" or "cannot settle" is fine. Route 14 has no margin, so it cannot be settled. Comparing with 52.1 wrongly adds Route 11, and usually Route 25, to the "above" list. Simple-formula margins also wrongly put 11 and 25 "above".
   - The work **differs, and the work is wrong**: It compares boarding shares with a one-way-trip share, making Route 11 "above" and Route 17 unsettled. Like for like reverses both.
6. WHAT COMMON MISTAKES GIVE. No time conversion: 1,904 usable, about 151 with no trip. One record per phone: 1,947 usable. November 11 kept: 2,148 usable. Income codes not read by version: system low-income near 70. OPX counted as a bus: 10,315 trips. Weights cut to the limit: 14,347 boardings. Race refusals all treated as unknown: minority 55.3.
   - The work **does not give this**: Lists what common errors would produce; the request did not need it.
7. ACCEPTABLE ALTERNATIVES. Spreading Route 4's excess factor over the rest of the route instead of joining directions (Route 4 minority becomes about 51.7, all else nearly the same). Leaving Route 4 over the limit to keep direction totals exact, if the note argues for it, can earn half of c6. Any sound way to fill in the 34 unknown transfer counts; treating them as one bus gives 11,131. Household sizes of 55 and 0 (two records) are typing errors and are treated as missing; they do not move any figure. Riders with income under \$25,000 are low-income whatever their household size, so those with household size refused can still be classed; leaving them out moves shares by a point or two on some routes, so allow 2.0 points in c8 if this is the only difference. A one-sided test for the column is fine if explained and Routes 4, 14 and 25 are still not called above. Output column names and layout are free as long as the 2022 measures are there.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Clock mismatch. The codebook says the tablets use US Mountain time (America/Denver); the memo says run log times come off the bus clock. Arizona does not observe daylight saving, which no file says. October stamps are an hour late and, left alone, most October interviews land on the next trip in the opposite direction (the tablet direction agrees with the log for about 8 percent of them, against 95 percent once converted). A professional converts by time-zone rule, because April is affected throughout.
- Duplicates and repeat riders. The brief asks for duplicates to come out. Only re-sent uploads are duplicates. Riders who share a raffle code were on separate boardings, which the memo allowed, and each boarding belongs in a weight that adds to boardings.
- Conflicting rules in SP-014. Section 5 combines cells, section 6 limits factors and section 7 demands exact totals by direction and period. They cannot all hold for Route 4 PM Peak outbound or for Route 14. A professional protects the route totals, joins directions on Route 4, lets Route 14 exceed the limit, and reports it.
- One-way trips. A trip with several buses has several chances to be sampled, so its weight is divided by the CVT buses used. OPX in the route list is another operator and must not be counted in that division.
- Sampling unit. The memo, not the brief, shows that assignments were drawn. The 2022 margins match the simple formula. A professional uses assignment-level variation and tells the client why margins grew. Route 14 has one assignment, and standard code gives it a margin of exactly 0.0, which must not be shown.
- Unlike bases. The route lines and the system line count different things, so the column the director will act on is biased toward "above" unless routes are compared with the boarding-based system share.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 8 | Number of usable fall records in the cleaned file, and the reasons given for the rest. | 2,051 usable records out of 2,336 export rows (accept 2,045 to 2,056), with every one of the other 285 rows listed with a reason. By route: 2 = 242, 4 = 338, 6 = 343, 8 = 242, 11 = 284, 14 = 26, 17 = 232, 19 = 143, 25 = 201. Reasons: 6 TEST rows, 60 repeat uploads, 118 stopped before finishing question 6, 4 with no trip in the run log, 97 from November 11. The split between reasons may differ slightly where a row fails two rules. |
| c2 | 10 | Tablet times are converted to Arizona time before interviews are matched to trips. | The tablets run on US Mountain time with daylight saving. Arizona does not change its clocks, so every interview before November 2, 2025 is stamped one hour later than the run log. The program converts with a time-zone rule (for example America/Denver to America/Phoenix) so April 2026, when every stamp will be an hour ahead, also comes out right. Check in the cleaned file: CVT25-11444, stamped 16:45:44 on October 29, is 15:45:44 local and belongs to A-18 trip 4, Route 8 IB, PM Peak. CVT25-10424 belongs to A-01 trip 4, AM Peak. |
| c3 | 7 | Repeat uploads are removed, but the same person interviewed on different trips is kept. | Two parts. (1) Rows with the same DEVICE and START\_TS are one interview sent again (58 interviews, 60 extra rows), and the fuller copy is kept: 21 have a partial first upload and a full later one, and 6 the reverse. Example: CVT25-11005 is kept and CVT25-10987 removed. (2) Rows that share a RAFFLE\_KEY but are separate interviews stay in: 104 phone codes appear twice (208 rows). The weights stand for boardings, so each boarding counts. Example: CVT25-12058 and CVT25-12155 both stay. |
| c4 | 4 | The two assignments worked on Tuesday, November 11 are left out of the weekday estimates. | All 97 usable interviews from A-38 and A-39 are set aside, because CVT ran Saturday service on Veterans Day and the boardings file leaves that day out. The exclusion is a date setting or similar that can be changed for April, and the note mentions it. |
| c5 | 6 | Boarding weights add up to the boardings file for each route, with small cells combined as specified. | Weights add to 2 = 1,420, 4 = 2,780, 6 = 2,050, 8 = 2,360, 11 = 1,890, 14 = 610, 17 = 1,640, 19 = 880, 25 = 1,010, total 14,640, each within 1. Sample factors, within 3 percent: Route 2 AM Peak (joined with Early AM, both directions) 4.43; Route 8 AM Peak 12.47; Route 25 Midday IB 3.98; Route 6 PM Peak OB 14.31. Routes are not mixed. |
| c6 | 8 | How the program settles the clash between the factor limit and the control totals. | The limit is 3.0 x 7.14 = 21.4. Two places break it: Route 4 PM Peak outbound (604 boardings, 17 records, factor 35.5) and Route 14 (610 boardings, 26 records, 23.5 even with the whole route in one cell). Best answer: keep every route total; on Route 4 join the two directions in the PM Peak (factor 14.8) or spread the excess within the route; on Route 14 let the factor go over the limit, since trimming only loses boardings. The note states both, says why, and says direction totals no longer match where cells were joined. |
| c7 | 9 | Number of one-way trips on an average weekday. | About 11,060 (accept 10,960 to 11,180). Each boarding weight is divided by the number of CVT buses in that rider's trip, counting the surveyed bus. Rides on OPX, the Old Pueblo Express, are not counted, because another operator runs it and its riders are not in the boardings file. The 34 riders who did not know their transfers are given a typical value and not dropped. Blank on form 1.0 is read as no transfers. |
| c8 | 7 | Low-income percentages for the routes and the system line. | Routes, within 1.0 point: 2 = 67.9, 4 = 51.0, 6 = 43.5, 8 = 85.1, 11 = 65.1, 17 = 42.1, 19 = 23.5, 25 = 64.4 (14 = 69.6, within 3). System line, weighted by one-way trips: 52.1, within 1.0. This needs the income codes read by form version on each record. |
| c9 | 7 | Minority percentages use the federal definition and keep riders whose status is known from one answer. | Anyone Hispanic, or who marks any race other than White, is minority, including those who mark White and another race. Hispanic riders who refused the race question (331 usable records, such as CVT25-10430) count as minority. System line 63.1; routes 2 = 67.2, 4 = 52.8, 6 = 61.5, 8 = 86.7, 11 = 80.6, 17 = 41.4, 19 = 40.3, 25 = 86.1, all within 1.0. Accept 51.5 to 53.0 for Route 4. |
| c10 | 10 | Margins treat each surveyor assignment, not each rider, as the unit that was sampled. | The memo shows that half-blocks (assignments) were drawn, AM and PM separately. The program works out margins from differences between assignments, by linearization, jackknife or bootstrap, with the weights. The system low-income margin falls between 3.3 and 6.8 points. Route low-income margins are mostly 7 to 16 points (Route 4: 12 to 19; Route 6: 11 to 18), with Routes 2 and 8 nearer 3 to 7. Other sound methods may differ a little; read the program or note to confirm the unit. |
| c11 | 7 | The low-income column compares route shares with a system share measured the same way. | Route lines are shares of boardings and the system line is a share of one-way trips. Low-income riders change buses more, so the boarding share (58.0) is about 6 points above the trip share (52.1), and comparing a route with 52.1 makes routes look more low-income than they are. The program compares routes with 58.0, or shows both comparisons, and the note says so. |
| c12 | 6 | The above-system calls for each route, including Route 14. | Above: 2 and 8. Not above: 17 and 19. Survey cannot settle it: 4, 11, 14 and 25. Route 6 may be "not above" or "cannot settle". Route 14 had a single assignment, so it shows no margin or is marked as not measurable, never 0.0 or a simple-formula margin. |
| c13 | 6 | The program runs on renamed and changed files without code edits and reports problems in plain words. | Test on copies. Rename the three data files. In the export change one Q9\_INC to 88. In the run log delete the eight A-02 rows from Trips. Following only the note, point the program at the new files and run it. It finishes; it reports the unknown income code and treats it as missing; it lists the 26 otherwise usable A-02 interviews as having no trip; it says Route 14 has 610 boardings and no records. Usable records become 2,025 and weights total 14,030. |
| c14 | 5 | The note gives Margaret the limits that matter before she picks routes. | In two pages or less and in plain words, the note says all three: (1) margins are wider than in 2022 because the 2022 figures treated each rider as a separate draw, so the 2022 margins were too small and the new survey is not worse; (2) Route 14 rests on one afternoon assignment of 26 riders; (3) Route 22, with 390 weekday boardings, was not surveyed and is not in the system line or the trip count. |

Fatal mistakes:

- The program does not run on the supplied files with Python, pandas, numpy and openpyxl, or no program is handed over.
- The output files were not produced by the program, or the fall answers are typed into the code, so it cannot be used in April.
- The expanded boardings do not come near the boardings file (total off by more than 10 percent from 14,640), so no figure in the table can be used.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
