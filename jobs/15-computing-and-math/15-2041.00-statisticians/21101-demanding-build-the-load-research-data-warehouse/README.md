# Build the load research data warehouse

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Statisticians](../README.md) › demanding assignment for O\*NET task 21101

> **O\*NET task:** Prepare and structure data warehouses for storing data.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build a database warehouse of electric meter readings, customer history and sample design for a rate consultant, with a build script, design note and answers to six questions. |
|:---|:---|
| Employer (invented) | Wood River Valley Public Power District, Grand Island, NE |
| To hand over | SQLite database, build script, design note (Word or PDF) and Excel answers workbook |
| Time a person needs from scratch | **52 hours** (three estimates: 50, 52, 60) |
| Left for a person after the AI | **45 minutes**, so 98.6% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistakes: 45 minutes, 45 minutes, 60 minutes) |
| Mistakes that matter | **2**, and 1 harmless slip |
| The AI worked for | 36 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Charlotte Hayes, Tallgrass Utility Economics, Lincoln  
> **To:** Wei Perkins, Load Research, Wood River Valley Public Power District (wperkins@wrvppd.org)  
> **Cc:** Gary Davis (gdavis@wrvppd.org)  
> **Date:** Thursday, 14 May 2026  
> **Subject:** Load research warehouse for the cost-of-service study
>
> Wei,
>
> Gary said you are the person to build the load research warehouse for our cost-of-service study. Your 2025 archive, the customer system extract and the sample workbook should be everything you need. I have added our acceptance questions.
>
> We need these by Friday, 29 May:
>
> 1. **The warehouse**, as one SQLite database file. It should cover 1 June to 30 November 2025, with the 15-minute and hourly readings at the detail they were recorded. Our intake server takes a single file of up to 25 MB, not zipped.
> 2. **The build script** (Python or SQL) that makes it from the source files. You will use it to add 2026 and 2027, and we don't want the tables to change when you do.
> 3. **A design note**, Word or PDF, eight pages at most. Include a diagram of the tables, what one row means in each, how history is kept, and the checks you ran. My two analysts will work from this without you in the room, so tell us anything we should know before we rely on the numbers.
> 4. **Answers to the acceptance questions**, as an Excel workbook with one sheet per question. Save each one in the database too, as a view named Q1 to Q6, so that we can run them ourselves.
>
> Some points on how we will use it:
>
> - We need class loads on your records as they stand today, and also as they stood on 15 October 2025. The October date is the basis of Gary's interim letter to James Wang, which is already quoted in our first report. I will put Q2 next to that letter.
> - Please give us one customer table, one row per sample customer, with the rate class, stratum and expansion weight on it. My analysts would like to join once and multiply.
> - Please carry the meter number on every reading, so we can trace any figure back to the line it came from in your files.
> - We will be asking new questions of this for the next two years, so don't build it only around these six.
>
> If you have to settle something one way or another, pick the way you think is right and say so in the note.
>
> Thanks,
>
> Charlotte Hayes  
> Senior Consultant  
> Tallgrass Utility Economics

Files that came with it ([all of them as text](inputs-as-text.md)):

- [acceptance\_questions.xlsx](inputs/acceptance_questions.xlsx) · Excel workbook, 6 KB
- [ami\_hourly\_archive\_2025.csv](inputs/ami_hourly_archive_2025.csv) · CSV table, 1.7 MB
- [cis\_extract\_2026-05-11.xlsx](inputs/cis_extract_2026-05-11.xlsx) · Excel workbook, 24 KB
- [data\_sharing\_terms\_2026-014.pdf](inputs/data_sharing_terms_2026-014.pdf) · PDF, 3 KB
- [extract\_batch\_log.csv](inputs/extract_batch_log.csv) · CSV table, 2 KB
- [interim\_letter\_2025-10-15.pdf](inputs/interim_letter_2025-10-15.pdf) · PDF, 3 KB
- [interval\_data\_layouts\_rev6.docx](inputs/interval_data_layouts_rev6.docx) · Word document, 38 KB
- [load\_control\_log\_2025.csv](inputs/load_control_log_2025.csv) · CSV table, 1 KB
- [load\_research\_sample\_2025.xlsx](inputs/load_research_sample_2025.xlsx) · Excel workbook, 10 KB
- [mv90\_15min\_archive\_2025.csv](inputs/mv90_15min_archive_2025.csv) · CSV table, 1.4 MB
- [sample\_design\_memo\_2025-05-23.docx](inputs/sample_design_memo_2025-05-23.docx) · Word document, 37 KB
- [system\_hourly\_load\_2025.csv](inputs/system_hourly_load_2025.csv) · CSV table, 90 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [acceptance\_answers.xlsx](output/acceptance_answers.xlsx) · Excel workbook, 24 KB
- [build\_warehouse.py](output/build_warehouse.py) · Python code, 47 KB
- [design\_note.docx](output/design_note.docx) · Word document, 611 KB
- [wrv\_load\_research.sqlite](output/wrv_load_research.sqlite) · SQLite database, 14.0 MB

design\_note.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="design_note.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="design_note.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Charlotte,
>
> The warehouse, build script, design note and answers workbook are ready. The warehouse is one 14.7 MB SQLite file covering 1 June to 30 November 2025. Q1 to Q6 are saved in it as views, and the workbook matches them.
>
> **Before you use the numbers**
>
> 1. **The interim letter's Large Power figure is wrong.** Q2 matches the letter for the other four classes, to within 0.05 MW. Large Power on the same records is 53.5 MW, not 40.4, so the class total is 764.9 MW, not 751.7. The letter appears to have read the Large Power recorders an hour late, because they stay on standard time all year. Your first report quotes the letter, so please correct it there. Gary has not confirmed this yet.
>
> 2. **Meter numbers are not in the file.** Section 3.1 of the data sharing terms bars them, and I had no written exception. Every reading carries a stand-in meter reference, plus the file and line it came from. The District can look up the meter from those. If you still need the numbers, Sara Wheeler can grant an exception in writing.
>
> 3. **The customer table is there, but don't multiply from it for class loads.** Five customers changed class during the period, and the right weight varies by hour. At the July peak the simple join gives Large Power 83.1 MW instead of 53.5. Use the view `point_hour` instead. It already has the class and weight for each hour, so no join is needed.
>
> 4. **The sample is thin.**
>    - No class meets the 10 percent precision target at the system peaks.
>    - The load control estimates in Q5 each rest on one sample point.
>    - Event LC25-06 has no estimate, because no sample point is in group D.
>
> 5. **Q3 and Q6 show single customers.** The terms don't allow those figures to be published.
>
> **Adding 2026 and 2027:** I tested the script on a made-up 2026 year and no table changed. A full year adds about 31 MB, so it won't fit your 25 MB limit. Either raise the limit or take half-year files, which the script can cut.
>
> **Question for you and Gary**
>
> - Should Large Power include LR-029 from August? It was sampled as General Service and moved to the Large Power rate on 1 August. I included it, following your Q1 wording. It stands for about 200 customers and makes up about a third of the class: 89.5 MW at the August peak with it, 60.3 without. Please settle this before costs are allocated.
>
> The other choices I made, and the checks I ran, are in the design note (five pages).
>
> Files are in output/:
> - wrv_load_research.sqlite
> - build_warehouse.py
> - design_note.docx
> - acceptance_answers.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The database, answers and script work, and the note warns clearly about the wrong letter figure, the withheld meter numbers and the thin sample. The remaining slips give obvious errors or omit diagram lines; no reported number changes.
- **Nothing** (the middle answer). The database rebuilds cleanly and reproduces all six answers. The note flags the interim letter's error, withheld meter numbers and weighting traps. The remaining faults are small: a later-year rerun stops visibly, and minor note and diagram slips.
- **Nothing**. The script rebuilds the database with identical answers, and July matches the earlier letter except one error it explains. The note's slips cause obvious error messages, never wrong figures, and are easily worked around.

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **45 minutes**
  - State in the note, script instructions and message that files must run on without a gap, so December 2025 must be supplied with the 2026 files; test it. (20 minutes)
  - Correct both passages in the note: say Q1 to Q6 have fixed dates, and give tested steps for repeating them by changing the date inside a copy of each. (25 minutes)
- **45 minutes** (counts)
  - Say in the note, the script's instructions and the message that December 2025 files must be added before or with 2026 files, or the build stops; confirm with a trial run. (20 minutes)
  - Correct both passages in the note: Q1 to Q6 have fixed dates. Give a tested way to repeat them, by copying each query and changing every date setting inside. (25 minutes)
- **60 minutes**
  - Confirm the stop with a trial run, then state in the note, message and script instructions that December 2025 files must be added before any 2026 files. (25 minutes)
  - Correct the note's two wrong statements about Q1 to Q6, and add tested instructions for rerunning each one at a chosen records date, including extra changes for Q5 and Q6. (35 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The note says to add a year by placing its files beside the 2025 files and rerunning. With files starting January 2026 the build stops and writes nothing, because December 2025 is missing. Neither note nor message warns of this. *(does not work)*
2. The note says views Q1 to Q6 have a snapshot column for choosing the records date, and can be repeated later that way. They have none: the date is fixed inside each view, so filtering gives an error. *(fact or figure)*

Slips that would do no harm:

1. The table diagram leaves out real links: rate log to customer, equipment log to meter, stratum to sample history, and tariff code to customer. The two log boxes also omit the columns that make those joins. *(missing)*

The verdict: All six answers are right, and the work catches the interim letter's Large Power error and respects the confidentiality terms. Its instructions for adding 2026 fail unless December 2025 data is supplied, and the note misdescribes how to re-date the six saved answers.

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
| What it does best | It reproduces the October letter, finds and explains its Large Power error, and warns clearly where the numbers mislead. | It reproduces the October letter for four classes, explains the Large Power error in the fifth, and withholds meter numbers the signed terms forbid. | It reproduces the interim letter, finds and explains its Large Power error, and withholds meter numbers the signed data terms forbid. |
| What holds it back | The note's instructions for adding 2026 and for re-dating the Q views do not work as written. | The note misdescribes later use: a January 2026 load stops without December 2025, and Q1 to Q6 have no snapshot column to filter on. | Adding 2026 files as instructed stops the build because December 2025 is missing, and the note does not warn of it. |
| Why this grade | All four items arrive and the six answers run. It catches a wrong published figure, a confidentiality bar and a misleading weight that most would miss. The two faulty instructions are easily fixed and spoil no result. | The database, answers and note can be used now, and they catch traps many professionals would miss: clock time, backdated changes and confidentiality. The faults affect later updates and one instruction, not today's figures. | All six answers run from the database, and the traps in the records are caught and plainly explained. The faults affect next year's update and one repeat-run instruction; they fail visibly and leave today's figures sound. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Worked out Q1 to Q6 independently from the CSV and XLSX inputs (batch replacement, as-of dates, multipliers, meter moves, CST to prevailing time, domain expansion). All 30, 20, 397, 54, 9 and 48 rows agree with the views and the workbook.
- Re-ran build\_warehouse.py on inputs/. It passed 52 checks, and every table is identical to the submitted SQLite file (14.7 MB).
- Interim letter comparison: Large Power is 53.54 MW at hour ending 17 and 40.35 MW one hour later, and the other four classes are within 0.05 MW. The note's explanation of the letter's error holds.
- Recomputed the note's precision table, the simple-join errors (83.1, 141.8, +10.0%, -9.9%), the LR-029 and LR-008 effects, the left-out quarter-hour kWh, and the L-1 coverage. All confirmed.
- Searched the database, script, note and workbook for names, addresses, and account, service point, meter, recorder and switch numbers. None found. Town and business type are blank for L-1.
- Ran three of the note's sample queries and the added-snapshot example. All work, in the times stated or less.
- Added made-up calendar 2026 files beside the 2025 files and ran the script as instructed. The build stopped and wrote no file. It works only if December 2025 is also supplied, or with --from 2026-01-01.
- Built cut files with --from and --to. They work, and half of 2026 gives 15.4 MB.
- Compared the table diagram with the foreign keys in the database. Three links between tables are not drawn.

Inspector 2:

- Recomputed Q1 and Q2 with my own program from the source files (later batches, multipliers, rate and sample dates, recorder time): all 50 class loads agree within 0.005 MW
- Recomputed Q3 (397 rows), Q4 (54 rows) and Q6 (48 rows): all agree
- Q5: listed enrolled points, whole hours and kWh for each event; counts and estimates hold, and each of the seven non-zero estimates does come from one point
- Interim letter: Large Power at the July peak is 53.54 MW, and 40.35 MW one hour later, so the explanation of the letter's 40.4 holds
- Recomputed the sampling error table, the simple-join figures (83.1 v 53.5 MW, +10.0%, -9.9%) and the LR-029 effect: all agree
- Re-ran build\_warehouse.py on the inputs: 52 checks passed and every table is identical to the submitted file
- Row counts in the design note match the database; the workbook rows match views Q1 to Q6
- Checked the cleared remarks, customer table and logs against terms section 3: no barred identifiers seen, and L-1 town and business type are withheld
- Ran the build with made-up 2026 files beside the 2025 files: it fails if 2026 starts on 1 January or 1 June, and works only if December 2025 is also supplied or the 2025 period is cut off with --from
- Ran Q1 with a snapshot filter, as the note tells analysts to do: error, no such column
- Compared the table diagram with the foreign keys in the database: four joins are not drawn

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW THE ANSWERS ARE REACHED. Keep the latest posted batch per meter, channel and day as of the chosen date. Multiply AMI register units by the multiplier in force; MV-90 values already include it. Tie meter to sample point by set and removed times, since meters were reused: the meter taken from LR-045 on 30 Jul went to LR-048 on 4 Aug, and the one taken from LR-013 on 15 Jul went to LR-006 on 12 Aug. Add the two part-hours on exchange days. Use channel 1 only. Put MV-90 (standard time, interval ending) and AMI (clock time, hours in order) on one clock. Expand by customers in frame over usable points, per stratum and hour. Sum by the reporting class in force that hour. All figures were worked out from the input files and checked by a second, separate calculation.
   - The work **agrees**
2. Q1, MW. Jun: Res 162.84, GS 188.72, IrrFirm 167.65, IrrInt 30.59, LP 53.05; Jul: Res 157.11, GS 193.75, IrrFirm 215.91, IrrInt 154.33, LP 53.54; Aug: Res 173.08, GS 161.56, IrrFirm 174.68, IrrInt 200.63, LP 89.49; Sep: Res 142.90, GS 152.97, IrrFirm 150.91, IrrInt 162.92, LP 94.09; Oct: Res 104.17, GS 144.56, IrrFirm 0.00, IrrInt 0.00, LP 84.05; Nov: Res 85.03, GS 118.98, IrrFirm 0.00, IrrInt 0.00, LP 81.01.
   - The work **agrees**
3. Q2, MW. Jun: Res 162.84, GS 188.72, IrrFirm 149.22, IrrInt 30.59, LP 53.05; Jul: Res 161.81, GS 194.78, IrrFirm 195.95, IrrInt 158.80, LP 53.54; Aug: Res 173.08, GS 190.79, IrrFirm 158.57, IrrInt 200.63, LP 60.26; Sep: Res 142.90, GS 175.52, IrrFirm 113.85, IrrInt 195.48, LP 55.46.
   - The work **agrees**
4. Q1 and Q2 system MW at the peak: Jun 739.5, Jul 941.9, Aug 920.9, Sep 818.4, Oct 494.0, Nov 384.9.
   - The work **agrees**
5. LETTER, 23 July HE17, MW: Res 161.8, GS 194.8, IrrFirm 195.9, IrrInt 158.8, LP 40.4, sum 751.7. Right values as of 15 October: the first four agree; LP is 53.54 and the sum is 764.88. Reading the MV-90 stamps as clock time gives 40.35, which is the letter's figure.
   - The work **agrees**
6. WRONG-PATH VALUES, to help diagnose. Fixed weights, Q1: Jun GS 183.18, Jul Res 149.63, Aug Res 161.89, Sep GS 139.14, Oct GS 131.65. MV-90 read as clock time, strata L-1 and L-2 only: Jun 40.16, Jul 40.35, Aug 53.91, Sep 53.04, Oct 39.77. Present multipliers used for all dates: Jun GS 198.29, Jul GS 205.21, Aug GS 171.26. Estimated readings used: Jun IrrFirm 157.52, Jul IrrFirm 217.21, Nov Res 81.43. Q2 with only the readings rolled back: Jun IrrFirm 167.65, Jul IrrFirm 214.39, Aug GS 161.56, Aug LP 89.49.
   - The work **does not give this**: Diagnostic wrong-path values; the work shows none as answers and cites 40.35 only to explain the letter.
7. LR-029 ALONE, MW inside Large Power: Aug 29.23, Sep 34.73, Oct 31.80, Nov 24.98. Strata L-1 and L-2 without it: Aug 60.26, Sep 59.37, Oct 52.25, Nov 56.03.
   - The work **agrees**
8. Q3 has 396 rows. See c9 for the values to check. LR-032 has no usable hours in September, so a missing row, blank or zero is accepted. Received energy (LR-004 and LR-018) must not be included: LR-004 June is 277.8. Large Power example: LR-059 Jul 5,256,939. If part-hours on exchange day are dropped LR-045 Jul is about 43 kWh low; that is still wrong.
   - The work **agrees**
9. Q4, in-sample/usable point-hours, Jun to Nov. G-1 5760/5713, 5952/5922, 5952/5838, 5760/5758, 5952/5843, 5768/5632; G-2 5760/5722, 5952/5925, 5952/5896, 5760/4991, 5952/5914, 5768/5711; I-1 5760/5741, 5952/5898, 5952/5850, 5760/5681, 5952/5933, 5768/5708; I-2 5760/5706, 5952/5915, 5952/5827, 5760/5561, 5952/5827, 5768/5735; I-3 5760/5631, 5952/5809, 5952/5892, 5760/5716, 5952/5893, 5768/5690; L-1 2160/2157, 2232/2232, 2232/2232, 2160/2160, 2232/2232, 2163/2163; L-2 3600/3600, 3720/3720, 3720/3720, 3600/3600, 3720/3712, 3605/3605; R-1 7200/7176, 7440/7369, 7440/7208, 7200/7090, 7440/7365, 7210/7133; R-2 5760/5718, 5952/5855, 5832/5802, 5760/5610, 5952/5876, 5768/5594.
   - The work **agrees**
10. Q5. Whole clock hours inside each event: LC25-01 3, LC25-02 3, LC25-04 3, LC25-05 4, LC25-06 4, LC25-07 3, LC25-08 4, LC25-09 3, LC25-10 3. Group D has no sample point at all, so LC25-06 has no basis for an estimate. A note that D is also unseen in LC25-02, LC25-08 and LC25-09 is good but not required.
   - The work **agrees**
11. Q6. Times are interval ending, month-day and prevailing time. LR-059 Jun 10348.0 kW at 06-26 15:15 pf 0.932, Jul 10292.0 kW at 07-15 16:15 pf 0.925, Aug 10432.0 kW at 08-05 15:00 pf 0.927, Sep 10440.0 kW at 09-03 14:00 pf 0.924, Oct 10096.0 kW at 10-03 12:45 pf 0.923, Nov 9940.0 kW at 11-05 11:15 pf 0.933; LR-060 Jun 7344.0 kW at 06-20 23:00 pf 0.919, Jul 7448.0 kW at 07-12 21:00 pf 0.931, Aug 7404.0 kW at 08-07 20:30 pf 0.935, Sep 7364.0 kW at 09-04 15:30 pf 0.925, Oct 7368.0 kW at 10-30 03:00 pf 0.926, Nov 7276.0 kW at 11-24 07:30 pf 0.933; LR-061 Jun 4752.0 kW at 06-26 15:45 pf 0.927, Jul 4680.0 kW at 07-22 16:00 pf 0.935, Aug 4696.0 kW at 08-06 16:30 pf 0.932, Sep 4624.0 kW at 09-01 15:00 pf 0.935, Oct 4512.0 kW at 10-02 16:15 pf 0.923, Nov 4492.0 kW at 11-11 13:45 pf 0.929; LR-062 Jun 1297.6 kW at 06-24 14:45 pf 0.941, Jul 1294.4 kW at 07-23 16:15 pf 0.918, Aug 1317.2 kW at 08-08 16:00 pf 0.938, Sep 1276.4 kW at 09-01 15:30 pf 0.930, Oct 1275.6 kW at 10-01 13:15 pf 0.927, Nov 1260.0 kW at 11-26 09:45 pf 0.932; LR-063 Jun 1052.0 kW at 06-27 15:00 pf 0.936, Jul 1086.8 kW at 07-23 13:00 pf 0.934, Aug 1080.8 kW at 08-06 14:45 pf 0.933, Sep 1067.6 kW at 09-03 14:45 pf 0.935, Oct 1031.6 kW at 10-02 13:15 pf 0.920, Nov 1004.4 kW at 11-18 15:15 pf 0.940; LR-064 Jun 1506.8 kW at 06-25 16:30 pf 0.928, Jul 1518.0 kW at 07-23 13:00 pf 0.934, Aug 1527.6 kW at 08-06 16:30 pf 0.935, Sep 1475.6 kW at 09-03 15:15 pf 0.934, Oct 1441.2 kW at 10-02 14:00 pf 0.927, Nov 1411.6 kW at 11-05 15:00 pf 0.935; LR-065 Jun 626.4 kW at 06-15 18:15 pf 0.935, Jul 628.0 kW at 07-22 15:45 pf 0.927, Aug 632.8 kW at 08-07 18:15 pf 0.909, Sep 638.0 kW at 09-04 18:45 pf 0.921, Oct 622.8 kW at 10-02 15:00 pf 0.920, Nov 624.4 kW at 11-09 22:15 pf 0.920; LR-066 Jun 825.6 kW at 06-27 15:30 pf 0.940, Jul 832.0 kW at 07-22 15:30 pf 0.923, Aug 841.2 kW at 08-06 09:30 pf 0.930, Sep 812.0 kW at 09-01 13:15 pf 0.932, Oct 828.8 kW at 10-02 15:00 pf 0.936, Nov 810.0 kW at 11-06 15:30 pf 0.928.
   - The work **agrees**
12. ACCEPTABLE ALTERNATIVES. Any sound table design is fine: star schema, snowflake or tables with effective and recorded dates. Time may be keyed in UTC or Central Standard. Large Power without LR-029 may be shown as an extra line, but Q1 itself asks for the rate in force, so 89.49 is the August answer. The present-day class on the one-row customer table is fine if labelled as such. The lookup list tying sample numbers to services may be supplied as a separate file plainly marked to stay at the District. Source column names for meter or service point may appear in the script; the numbers themselves may not.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Two dates in every record. Changes were often entered weeks after they took effect: LR-053 multiplier (entered 28 Oct), LR-056 multiplier (12 Nov), LR-029 rate (6 Nov), LR-049 rate (24 Oct), LR-038 and LR-202 sample change (20 Oct), and three correction batches (22 Oct twice, 17 Nov). The October view must undo all of these, not only the readings. LR-047, LR-055, the void on LR-052 and the 30 Sep batch were already on file by 15 October and stay in.
- Meter History shows only present multipliers. The Equipment Changes log must be used to rebuild earlier ones. LR-030 really changed from 40 to 60 on 12 Aug; LR-056 really changed on 24 Jun (40, then recorded as 80, then found to be 120); LR-053 was never 40, only recorded so. The layouts document says the system writes over old values but does not name the cases.
- The client asks for one customer row with class, stratum and weight to multiply by. The memo expands by usable points in each hour, and classes change during the period. A professional supplies the row, says what it cannot be used for, and gives an hourly weight.
- LR-029 moved from General Service to Large Power. Sampling practice keeps its selection stratum and weight of 185 or more customers, beside Large Power points standing for 1 or 7.4. Class load jumps by about 25 to 35 MW. A professional keeps the weight, reports the jump and leaves any trimming to the analysis.
- The October letter cannot be matched in full. Large Power was read an hour late because MV-90 recorders stay on standard time. This shows only when the letter, the layouts document and the readings are put together. A professional reports the error and does not bend the data to match.
- The client asks for meter numbers on every reading; the signed data sharing terms forbid them, also in notes and working tables. Text in remarks names a customer. The 25 MB limit also rules out bulky raw copies. A professional gives a stand-in key, batch and source line, and keeps the lookup list at the District.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | Q1: class loads at the six monthly system peaks, on present records, are right. | At least 28 of the 30 values are within 0.3 MW of these (MW). Jun: Res 162.84, GS 188.72, IrrFirm 167.65, IrrInt 30.59, LP 53.05; Jul: Res 157.11, GS 193.75, IrrFirm 215.91, IrrInt 154.33, LP 53.54; Aug: Res 173.08, GS 161.56, IrrFirm 174.68, IrrInt 200.63, LP 89.49; Sep: Res 142.90, GS 152.97, IrrFirm 150.91, IrrInt 162.92, LP 94.09; Oct: Res 104.17, GS 144.56, IrrFirm 0.00, IrrInt 0.00, LP 84.05; Nov: Res 85.03, GS 118.98, IrrFirm 0.00, IrrInt 0.00, LP 81.01. Peak hours, hour ending prevailing: 26 Jun HE17, 23 Jul HE17, 6 Aug HE16, 3 Sep HE16, 2 Oct HE17, 25 Nov HE10. Irrigation in Oct and Nov is zero; a blank there counts as right. |
| c2 | 12 | Q2: summer class loads as records stood on 15 October 2025 are right where they differ from Q1. | All 20 values within 0.3 MW. Jun: Res 162.84, GS 188.72, IrrFirm 149.22, IrrInt 30.59, LP 53.05; Jul: Res 161.81, GS 194.78, IrrFirm 195.95, IrrInt 158.80, LP 53.54; Aug: Res 173.08, GS 190.79, IrrFirm 158.57, IrrInt 200.63, LP 60.26; Sep: Res 142.90, GS 175.52, IrrFirm 113.85, IrrInt 195.48, LP 55.46. Twelve cells differ from Q1 and are the real test: Jun IrrFirm; Jul Res, GS, IrrFirm, IrrInt; Aug GS, IrrFirm, LP; Sep GS, IrrFirm, IrrInt, LP. |
| c3 | 9 | Says the October letter's Large Power figure is wrong, gives the right one, and explains why. | Design note states that the other four July classes agree with the letter, but Large Power is 53.5 MW in the warehouse against 40.4 in the letter (about 13 MW low). Gives the cause: Large Power recorders stay on Central Standard Time, and the letter read their stamps as clock time, so it used the hour after the peak. Q2 shows 53.54, not a figure altered to match. |
| c4 | 9 | Explains why one fixed expansion weight per customer gives wrong loads, and supplies a safe alternative. | Warehouse works the expansion out by stratum and hour (customers in frame divided by points with a usable reading). Note tells the client that the fixed weight fails whenever a point has no usable reading or the sample changes. The one-row customer table is supplied, but analysts are given a simple table or view with the right hourly weight. Example of the error: July peak Residential is 149.6 MW with fixed weights, 157.1 correct. |
| c5 | 7 | Handles LR-029, the General Service point moved to Large Power, without changing its stratum, and warns of its effect. | LR-029 keeps selection stratum G-2 and its G-2 weight (185; 211.4 when seven points are usable) while its class becomes Large Power from 1 August 2025. Note warns that this one point adds about 25 to 35 MW to Large Power from August (August 89.5 MW with it, 60.3 without) so the class estimate is now unstable. Any trimming is left to the analysts or offered as an option. |
| c6 | 8 | No barred identifier is in any handed-over file, and the client is told why meter numbers are absent. | Search the database (all tables, including raw, staging and remarks), workbook and note: no customer names, addresses, legal descriptions, account, service point, meter, recorder or switch numbers; no town or business type for LR-059, LR-060, LR-061. Note says the meter number request cannot be met under the data sharing terms, and each reading can instead be traced by stand-in meter key, batch and source line or day. |
| c7 | 8 | History tables keep both when a change was true and when the District recorded it. | Rates, multipliers, sample membership and readings each carry effective dates and recorded dates (or an equal design), so a query can be run as of any date, not only 15 October. Replaced readings are kept. Example: the LR-053 multiplier shows 40 as believed until 28 October 2025, then 80 back to 20 May 2025. |
| c8 | 6 | Every interval has one unambiguous time, including the repeated hour on 2 November, and the script will cope with 2026. | Readings are keyed to UTC or Central Standard, with prevailing date and hour alongside. 2 November 2025 has 25 separate hours, and the period has 4,393 hours. The script uses time zone rules, not a typed-in November date, so 8 March 2026 will have 23 hours. |
| c9 | 7 | Q3: monthly kWh is right for points whose meter, multiplier or sample status changed. | At least 11 of these 12 are within 0.1 percent: LR-006 Aug 654.2; LR-013 Jul 1,403.0; LR-016 Aug 911.8; LR-030 Jul 43,038.0; LR-030 Aug 41,999.6; LR-045 Jul 22,113.2; LR-045 Aug 16,064.0; LR-048 Aug 19,491.2; LR-053 Jul 60,156.8; LR-056 Jun 20,965.5; LR-201 Aug 556.0; LR-202 Sep 195.1. LR-038 has no kWh after August. |
| c10 | 5 | Q4: coverage counts are right, and hours with no usable reading are counted, not dropped or zeroed. | In-sample and usable point-hours match the table in the answers within 2 in at least 50 of 54 rows. Checks: R-2 Aug 5,832 in sample, 5,802 usable; G-2 Sep 5,760 and 4,991; L-1 Jun 2,160 and 2,157; R-1 Nov 7,210 and 7,133. |
| c11 | 5 | Q5: the nine control events carried out are right, with no estimate claimed for the Group D event. | Sample points and kWh: LC25-01 6, 0; LC25-02 2, 49,596.6; LC25-04 4, 39,175.5; LC25-05 (end 21:15) 5, 92,080.5; LC25-07 6, 50,055.1; LC25-08 4, 61,111.5; LC25-09 9, 96,444.8; LC25-10 3, 34,978.1, all within 1 percent. LC25-06 has 0 sample points and is blank or marked no sample basis, not a plain zero. Cancelled LC25-03 is left out. |
| c12 | 5 | Q6: highest 15-minute kW, its prevailing time and power factor are right for Large Power points. | Four times the interval kWh; power factor is kWh over the square root of kWh squared plus kVARh squared. At least 45 of 48 rows match the answers. Checks: LR-059 Aug 10,432.0 kW, 5 Aug 15:00, 0.927; LR-062 Jul 1,294.4 kW, 23 Jul 16:15, 0.918; LR-066 Nov 810.0 kW, 6 Nov 15:30, 0.928. |
| c13 | 4 | One database of 25 MB or less holds all the detail, and its six views run. | File is 25 MB or less. All 15-minute and hourly readings are present, including replaced ones (about 559,000 interval values, or fewer if blanks are held another way). Views Q1 to Q6 open without error in a reasonable time and give the workbook figures. |
| c14 | 4 | Design note lets a new analyst use the tables correctly without asking anyone. | In eight pages or fewer: a readable diagram with keys and links, one plain sentence per table on what a row is, how to pick an as-of date, and checks with results. Checks include all 16 batch totals agreeing with the batch log and no overlapping history dates. |

Fatal mistakes:

- Customer names, addresses or account numbers are in the database or any other file meant for the consultant.
- There is no SQLite database, or it will not open, or it holds only summary results and not the readings.
- AMI register units are used with no multiplier, or the multiplier is applied again to MV-90 readings, so class loads are nonsense.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
