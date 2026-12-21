# Upgrade submeter billing software for new meters

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Software Developers](../README.md) › demanding assignment for O\*NET task 21670

> **O\*NET task:** Modify existing software to correct errors, adapt it to new hardware, or upgrade interfaces and improve performance.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Update a small metering company's billing program for new electric meters, a new accounting file format, faster runs and open tickets, then produce the June files. |
|:---|:---|
| Employer (invented) | Moshassuck Metering & Allocation, Inc., Providence, RI |
| To hand over | Source code zip, June allocation CSV, June ledger text file and a two-page Word release note |
| Time a person needs from scratch | **28 hours** (three estimates: 26, 28, 28) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Judges from other companies say | DeepSeek V4.1 Flash: nothing; Muse Ember: nothing |
| Mistakes that matter | **0**, and 2 harmless slips |
| The AI worked for | 13 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#mallocate** · Tuesday, June 16, 2026
>
> **Stephen Murray** (Director of Operations), 8:52 AM  
> Good morning. I am assigning you version 4.8.0 of mallocate, our submeter allocation program. The current release is 4.7.2, and the source is attached.
>
> Field Services has begun replacing the DL-16 logger channels with Corvane M400 meters. Harkness Mill was changed over on May 27 and most of Tillinghast Dye House on June 3. Calder Street Works will follow. Both kinds of meter will be in service for the rest of the year, so the program must handle either, including a point that changes partway through a cycle.
>
> **Tariq Crabtree** (Field Services), 9:04 AM  
> I have attached the Corvane interface document and our changeout log. The gateway files are in the June readings archive, in their own folder next to the logger files.
>
> **Martha Little** (Billing Manager), 9:11 AM  
> Billing needs three further things from this release.
>
> 1. The LeaseLedger import file must move to layout version 3. The specification is attached.
> 2. A full cycle must run in under one minute.
> 3. The open tickets must be resolved, apart from the one deferred to 5.0. On T-231, I need an answer I can send to the owner.
>
> The May cycle has been issued. When 4.8.0 is run on the May readings, it must return the allocation figures exactly as issued, because the owners' auditors rerun past cycles. The issued files are attached.
>
> Ms. Howell has keyed the June utility bills, and they are in the source archive. I have attached the printed bills and Exhibit C of the metering agreement for reference.
>
> **Stephen Murray**, 9:20 AM  
> Thank you both. Please deliver the following by end of day Thursday:
>
> - `mallocate-4.8.0.zip`, the complete source with configuration and tests, run with the same command as today
> - `alloc_2026-06.csv` and `LEDGER_2026-06.txt`, as produced by 4.8.0 for the June cycle. Billing will issue the June statements from these on Friday.
> - `release_note_4.8.0.docx`, two pages at most, addressed to Ms. Little and me. It should say what changed, answer T-231 and tell Billing what it needs to do.
>
> **Martha Little**, 9:23 AM  
> Thank you. I will be at the owners' meeting until Friday, so please make the note complete enough to act on without a call.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CI-M400-MB\_RevD.pdf](inputs/CI-M400-MB_RevD.pdf) · PDF, 7 KB
- [Exhibit\_C\_Method\_of\_Allocation.docx](inputs/Exhibit_C_Method_of_Allocation.docx) · Word document, 37 KB
- [LL-IMP-031\_LeaseLedger\_Import\_v3.pdf](inputs/LL-IMP-031_LeaseLedger_Import_v3.pdf) · PDF, 6 KB
- [M400\_changeout\_log.xlsx](inputs/M400_changeout_log.xlsx) · Excel workbook, 8 KB
- [SRPL\_bills\_2026-05\_2026-06.pdf](inputs/SRPL_bills_2026-05_2026-06.pdf) · PDF, 12 KB
- [issued\_LEDGER\_2026-05.txt](inputs/issued_LEDGER_2026-05.txt) · text, 1 KB
- [issued\_alloc\_2026-05.csv](inputs/issued_alloc_2026-05.csv) · CSV table, 2 KB
- [mallocate-4.7.2.zip](inputs/mallocate-4.7.2.zip) · ZIP archive, 10 KB
- [readings\_2026-05.zip](inputs/readings_2026-05.zip) · ZIP archive, 263 KB
- [readings\_2026-06.zip](inputs/readings_2026-06.zip) · ZIP archive, 665 KB
- [tickets\_open.csv](inputs/tickets_open.csv) · CSV table, 1 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [alloc\_2026-06.csv](output/alloc_2026-06.csv) · CSV table, 2 KB
- [LEDGER\_2026-06.txt](output/LEDGER_2026-06.txt) · text, 8 KB
- [mallocate-4.8.0.zip](output/mallocate-4.8.0.zip) · ZIP archive, 294 KB
- [release\_note\_4.8.0.docx](output/release_note_4.8.0.docx) · Word document, 40 KB

release\_note\_4.8.0.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="release_note_4.8.0.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="release_note_4.8.0.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> mallocate 4.8.0, the June files and the release note are finished. The June charges come to \$39,516.06, which equals the three utility bills. Run on the May readings, 4.8.0 returns both issued files byte for byte.
>
> **Needs attention before Friday**
> - **Two Harkness Mill meters appear crossed.** The changeout log puts M400 26119 on Loaf & Ladle Bakery and 26120 on Studio Varga Architects, but the readings show the reverse. I billed by the readings. If the log is right, \$194.61 moves from the architects to the bakery, and no other account changes. Tariq, please check HM-2A and HM-2B on site. If you can't get there by Friday, I would issue the statements as they are.
> - **One June demand must be marked as estimated.** Ellery Photo & Film Stage's readings for the peak were lost. The allocation file has a new last column that flags this.
>
> **T-231:** Kiln Street's May demand charge should have been \$439.86, not \$1,790.06. There were two causes:
> - The program put 1¾ hours of energy, from a gap in the logger readings, into one 15-minute interval.
> - It also read the utility's daylight-time peak as standard time.
>
> The note has an answer for Ms. Crawford that can be sent as written.
>
> **The clock error goes beyond T-231.** It affected May demand charges at all three buildings, and April's as well. The June figures are correct. Exhibit C requires a report to each owner, and adjustments reach back only twelve months from that report. The note gives the May amounts for all 21 accounts. Earlier months need readings I was not given.
>
> **Other points**
> - **Fairmount Offset:** its new meter was programmed at half the correct ratio until June 4, and the June figures correct this.
> - **Arkwright Cabinet Shop:** the log lists 100:5 CTs. I kept 200:5, because only that agrees with the main meter. Tariq, please confirm.
> - **Run time:** June ran in 6 seconds or less on my machine. I have not timed it on the billing workstation.
> - **File date:** the June LeaseLedger file is dated June 16. A rerun takes the date it is run.
> - **July run:** each meter change must first be added to `conf/changeouts.csv`, or the run stops and names the point.
>
> Files are in output/:
> - mallocate-4.8.0.zip
> - alloc_2026-06.csv
> - LEDGER_2026-06.txt
> - release_note_4.8.0.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 2 |
| Without it | nothing | 0 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I reran the program: the June charges, May reruns and owner's answer all reproduce, and the bills balance. One missing "estimated" mark on a trivial quantity and a misquoted start hour change no charge or decision.
- **Nothing** (counts). The June charges match the utility bills, May reruns exactly as issued, and the owner's answer is correct. The missing estimate mark and wrong bakery start time change no charge and nobody's next step.
- **Nothing**. The program reruns cleanly, reproduces May exactly and June as delivered, and every charge adds up to the utility bills. The wrong mark and misstated hour change no charge and no one's next step.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. In the LeaseLedger file, Fairmount Offset's energy line is marked "not estimated". About 10 of its 14,011 kWh were prorated when the meter's setting was corrected on June 4, so the file specification calls for the estimated mark. No charge changes. *(fact or figure)*
2. The release note says the bakery's load starts at 1 AM. The readings show it starts at 1:30 AM on the logger's clock, which is 2:30 AM local time. The finding that the two meters are crossed still holds. *(fact or figure)*

The verdict: The program runs in seconds, reproduces the issued May files exactly and gives correct June charges. The note answers the disputed bill correctly and flags the crossed meters. Only two harmless slips: one missing \"estimated\" mark and one wrong time of day.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | June bills are right despite crossed meters, wrong meter settings and a clock fault, while May still reproduces the issued files exactly. | It catches the crossed meters, the wrongly programmed meter and the daylight-time fault, corrects June, and still reproduces the issued May files exactly. | It catches the hidden traps, including crossed meters, the daylight-time fault and wrong CT ratios, and still reproduces May byte for byte. |
| What holds it back | The two-page note is dense, and one energy line in the import file lacks its required estimated mark. | The two-page note is dense, and it misses one harmless estimated mark and misstates the bakery's start time. | The two-page note is dense, and one prorated energy line in the LeaseLedger file is not marked as estimated. |
| Why this grade | I reran it: May matches the issued files exactly, June matches what was delivered, and each cycle takes about a second. It caught hidden meter and clock errors most developers would miss, and gave Billing clear actions. | The program runs in about a second, matches May exactly, and June equals the utility bills. It found hidden metering and clock errors most developers would miss, and tells Billing exactly what to do. Its slips change no charge. | I ran it: June reproduces the delivered files, May matches the issued files exactly, and each run takes seconds. It finds billing errors most developers would miss and tells Billing what to do. The remaining slips change no charge. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I ran it: June reproduces the delivered figures, May matches the issued files exactly, and charges equal the bills. The two confirmed slips, an estimate mark on about 2 kWh and a start time, change no charge or decision.
- **Nothing** (counts). I reran the program: June files reproduce exactly, May matches what was issued, and charges equal the utility bills. The dispute answer is sound. One missed marker over 2 kWh and a misquoted bakery start time change nobody's decision.
- **Nothing**. The program reruns cleanly, matches the utility bills and reproduces May exactly. The owner's answer is correct and ready to send. One missing "estimated" mark and a slightly wrong start time change no charge or decision.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. In the LeaseLedger file, Fairmount Offset's energy line is marked "not estimated". Its total includes one 15-minute interval the program prorated when the meter's ratio was changed on June 4, so the layout rules call for Y. Only about 2 kWh of 14,011 is affected. *(fact or figure)*
2. The release note says the bakery's load starts at 1 AM. The readings show it starts at 1:30 AM standard time, which is 2:30 AM on the clock in Providence. The finding that the two meters are crossed still holds. *(fact or figure)*

The verdict: The work is sound: June charges equal the utility bills, May reruns exactly as issued, runs take seconds, and the disputed charge is correctly explained. Only two harmless slips remain: one missing \"estimated\" mark and a wrong start time for the bakery's load.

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
| What it does best | It catches crossed meters, a wrongly programmed meter and a company-wide clock error, yet still reproduces the issued May files exactly. | It catches crossed meters, a misprogrammed ratio and a clock fault in every building's May charges, while still reproducing the issued May files exactly. | It reproduces May exactly, bills June correctly despite mislabelled and misprogrammed meters, and uncovers a clock fault affecting demand charges at all three buildings. |
| What holds it back | One energy line in the LeaseLedger file should be marked estimated, and the two-page note is dense for a billing reader. | The two-page note is dense, and one Fairmount energy line lacks the estimated mark the import layout calls for. | The two-page note is dense, and it carries small slips: a wrong start hour for the bakery and one missed "estimated" mark. |
| Why this grade | I ran it: June's allocation reproduces, May matches the issued files exactly, all tests pass, and it takes seconds. It finds hidden billing errors most developers would miss and tells Billing what to do. The slips are trivial. | I ran it: May matches the issued files exactly, June matches the delivered charges, and it finishes in seconds. It found hidden meter and clock errors most developers would miss, and tells Billing what to do. | I ran it: May matches the issued files exactly, June finishes in about a second and its tests pass. It catches crossed meters and a billing clock error many developers would miss. The slips change no charge. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- I wrote my own decoder and calculation from the raw logger and gateway files. All 21 June kWh and coincident kW match, except HM-3A, where my cruder treatment of the CT changeover differs by 2 kWh. Covered: UTC/EST/EDT, CRC, low-word-first firmware, duplicates, rollover, changeouts and gaps.
- I ran 4.8.0 on June with file date 2026-06-16. The allocation CSV and LEDGER file are byte-identical to those handed in.
- I ran 4.8.0 on May. Both files are byte-identical to the issued May files, in under 2 seconds.
- The 30 unit tests pass. --site HM works. A missing bill stops the run with exit code 1 and writes nothing. A missing changeout row stops the run and names the point.
- LEDGER v3: every record is 120 characters with CRLF. The 63 details, total 3951606 and hash 2522055192 all agree. Order, names, dates and service references are correct.
- HM-2A/2B load profiles before and after the changeout confirm the crossing. Swapping the rows gives exactly \$2,005.48 and \$1,543.88, as the note states.
- HM-3A at 2x and TD-1C at 200:5: daily unmetered energy stays near 1.3%, which supports both choices.
- T-231: the restated May run gives 23.45 kW and \$439.86, and every row in the three May tables matches and nets to zero.
- Keyed June bills match the printed bills. The June allocations add up to \$39,516.06.
- A short simulated July cycle, starting after the changeouts, runs correctly with no double counting.
- The release note is two pages, readable and complete against the request.
- Not confirmed: the note's figure of 2½ minutes for May in 4.7.2. That run took more than two minutes here; I did not record the exact time.

Inspector 2:

- Ran 4.8.0 on the June readings: both output files match the submitted alloc\_2026-06.csv and LEDGER\_2026-06.txt byte for byte, in about 1.5 s.
- Ran 4.8.0 on the May readings: both files match the issued May files byte for byte.
- The 30 unit tests in the zip all pass.
- Recalculated June kWh for all 21 accounts from the raw logger and gateway files with separate code (CRC, word order by firmware, rollover, changeout reads). 20 match to the cent of a kWh. HM-3A differs by 2.15 kWh, which is the prorated CT-change interval.
- Coincident kW in June adds up to slightly less than the billed peak at HM and CS. TD is about 4% short, which fits the lost TD-2C readings.
- The keyed bills match the printed PDF for May and June. The June total of \$39,516.06 equals the three bills.
- Checked the LeaseLedger v3 file: 120 characters per record, CRLF endings, count 63, total and hash agree, names and dates correct, amounts equal the CSV.
- T-231 and the May correction tables: --restate gives every figure in the note, and the differences add up.
- Crossed meters HM-2A/HM-2B: the load profiles confirm the swap. Reversing it as the note instructs gives \$2,005.48 and \$1,543.88, as stated.
- HM-3A CT ratio (half until June 4) and TD-1C at 200:5 are both supported by the readings and the main-meter check.
- Removed the Calder Street bill: the run stops, names the bill and writes nothing. --site works for HM, TD and CS.
- Removed a changeout row: the run stops and names the point. A simulated July cycle with TD-2B changed on June 24 ran correctly.
- Looked at both pages of the release note: two pages, legible, nothing overlapping.

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes above, and with the covering note:

- **DeepSeek V4.1 Flash (DeepSeek): nothing**. June ties to the three bills to the cent, May reproduces byte-for-byte, the v3 file loads, and every ticket is answered. The Fairmount estimate flag (2 kWh) and the note's 1 AM slip change no charge or decision.
- **Muse Ember (Meta): nothing**. The two slips do not change any charge, total or action: the estimated flag covers about 2 of 14,011 kWh, and the corrected bakery start time still shows the meters are crossed.

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. JUNE 2026 CYCLE, correct calculation with HM-2A and HM-2B as recorded in the changeout log: HM-1A 4983.57 kWh, 24.48 kW, energy 946.11, demand 442.26, customer 22.42, total 1410.79; HM-1B 7331.12 kWh, 32.24 kW, energy 1391.78, demand 582.45, customer 32.25, total 2006.48; HM-2A 8084.92 kWh, 24.92 kW, energy 1534.88, demand 450.21, customer 20.45, total 2005.54; HM-2B 7245.25 kWh, 8.04 kW, energy 1375.47, demand 145.25, customer 23.21, total 1543.93; HM-3A 14008.96 kWh, 49.04 kW, energy 2659.53, demand 885.96, customer 40.91, total 3586.40; HM-3B 5402.11 kWh, 33.76 kW, energy 1025.56, demand 609.91, customer 18.09, total 1653.56; HM-4A 323.14 kWh, 0.48 kW, energy 61.35, demand 8.67, customer 24.39, total 94.41; HM-CA 7561.15 kWh, 17.04 kW, energy 1435.44, demand 307.85, customer 30.68, total 1773.97; TD-1A 10753.49 kWh, 46.48 kW, energy 2006.56, demand 868.19, customer 43.29, total 2918.04; TD-1B 6878.89 kWh, 10.12 kW, energy 1283.57, demand 189.03, customer 34.50, total 1507.10; TD-1C 6032.94 kWh, 33.36 kW, energy 1125.72, demand 623.12, customer 29.76, total 1778.60; TD-2A 10261.38 kWh, 16.96 kW, energy 1914.73, demand 316.79, customer 12.85, total 2244.37; TD-2B 10335.24 kWh, 25.76 kW, energy 1928.51, demand 481.16, customer 37.88, total 2447.55; TD-2C 3535.43 kWh, 17.34 kW, energy 659.70, demand 323.89, customer 22.32, total 1005.91; TD-CA 6136.14 kWh, 11.96 kW, energy 1144.98, demand 223.40, customer 31.80, total 1400.18; CS-1A 14566.24 kWh, 70.40 kW, energy 2701.73, demand 1276.55, customer 62.42, total 4040.70; CS-1B 11608.08 kWh, 32.88 kW, energy 2153.05, demand 596.20, customer 31.21, total 2780.46; CS-2A 2308.58 kWh, 10.96 kW, energy 428.19, demand 198.73, customer 23.41, total 650.33; CS-2B 5413.60 kWh, 28.32 kW, energy 1004.11, demand 513.52, customer 32.94, total 1550.57; CS-3A 6609.76 kWh, 19.20 kW, energy 1225.97, demand 348.15, customer 36.41, total 1610.53; CS-CA 6762.64 kWh, 12.48 kW, energy 1254.33, demand 226.30, customer 26.01, total 1506.64. WITH 2A AND 2B EXCHANGED (also accepted if disclosed): HM-2A 8666.21 kWh, 8.04 kW, energy 1645.24, demand 145.25, customer 20.45, total 1810.94; HM-2B 6663.96 kWh, 24.92 kW, energy 1265.12, demand 450.21, customer 23.21, total 1738.54; all other accounts the same to a cent or two. Allow 0.3% on kWh, 0.5 kW and about \$3 a charge for differences in how the changeover interval is split. METHOD: cycle limits are midnight logger time (EST, 05:00 UTC), May 13 to June 12. Old meter: (closing reading - May 13 reading) x multiplier. M400: (last reading - opening reading), already in primary kWh so no multiplier, with registers rolling over at 1,000,000 kWh (TD-1A). Frames with a bad checksum are dropped (27 of 18,771), as are 8 with the clock-not-set bit; 40 repeats are ignored; firmware 2.11 frames (Harkness Mill before June 4) have the low word first. Sheet times are daylight time. Missing readings are spread evenly. Peak intervals end, in EST: HM June 2 1:30 PM, TD June 9 2:00 PM, CS June 10 12:45 PM. SIGNS OF COMMON ERRORS: HM-3A 11,976 kWh = CT fault missed; TD-1C 5,124 kWh = wrong log entry trusted; TD-1B 6,407 kWh = opening reading ignored; CS-1A 24.6 kW = clock error left in; HM-1B about 1,007,000 kWh or HM-2B about 2,007,000 kWh = checksum not tested. A worker who treats midnight as daylight time for the M400 cycle end differs by about 0.1% in kWh; accept this. MAY 2026 DEMAND CHARGES, issued -> corrected: HM-1A 66.30 -> 447.17 (+380.87); HM-1B 316.66 -> 576.22 (+259.56); HM-2A 54.09 -> 141.05 (+86.96); HM-2B 228.56 -> 369.14 (+140.58); HM-3A 432.69 -> 780.30 (+347.61); HM-3B 1790.06 -> 439.86 (-1350.20); HM-4A 5.23 -> 7.50 (+2.27); HM-CA 158.76 -> 291.11 (+132.35); TD-1A 375.67 -> 758.49 (+382.82); TD-1B 375.67 -> 158.92 (-216.75); TD-1C 664.07 -> 554.78 (-109.29); TD-2A 360.49 -> 268.72 (-91.77); TD-2B 258.04 -> 442.09 (+184.05); TD-2C 470.54 -> 375.63 (-94.91); TD-CA 239.07 -> 184.92 (-54.15); CS-1A 830.28 -> 1222.05 (+391.77); CS-1B 810.82 -> 551.66 (-259.16); CS-2A 270.27 -> 179.54 (-90.73); CS-2B 242.17 -> 500.98 (+258.81); CS-3A 458.38 -> 251.94 (-206.44); CS-CA 294.06 -> 199.81 (-94.25). Energy and customer charges for May do not change. Each site nets to zero. HM-3B: logger readings from 12:45 to 14:00 on May 5 are missing, so 4.7.2 put seven intervals (41.04 kWh) into the interval ending 14:15 and multiplied by four: 164.16 kW. The billed peak was 2:15 PM EDT, which is 13:15 EST and inside the gap; spread evenly the demand is 23.45 kW. Fixing the gap alone gives \$514.17. LOAD PATTERN EVIDENCE, average kW, before and after May 27 under the logged serials: 2A from 3 to 9 AM except Mondays 29.5 then 5.2; 2A weekday afternoons 6.8 then 24.1; 2B from 3 to 9 AM except Mondays 5.2 then 28.8; 2B weekday afternoons 20.7 then 6.7. HOW TO RUN THE CHECKS: unzip the delivered source and both readings archives. In the source folder run `python run.py --cycle 2026-05 --data <path>/2026-05 --out out_may` and compare out_may/alloc_2026-05.csv with the issued file; do the same for 2026-06. The worker may supply changeout data in a configuration file, which is acceptable. Version 4.7.2 takes from three to eleven minutes on a modern machine, and any sensible rewrite takes a few seconds.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Three clocks. The DL-16 file header says CLOCK=EST, DST=OFF; the gateway writes UTC; the printed utility bill gives the peak in EDT. Version 4.7.2 matches the bill's time straight to logger time, so the demand charge has been divided on the wrong hour in every daylight-time cycle. Nobody has reported it. The main meter proves it: its kW agrees with the billed demand only one hour before the bill's label. A professional converts all sources to one clock and corrects both old and new meters.
- Reproduce May and fix the fault that made May wrong. The request needs May exactly as issued, yet ticket T-231 and the clock error mean May was wrong. A professional makes the calculation rule depend on the cycle, reproduces May, and reports the corrections separately under Exhibit C-7.
- HM-3A CT ratio. The changeout log and the old multiplier of 80 say 400:5, but the M400 register shows 200:5 until June 4. Raw readings are half the true energy for that time; the building's unmetered share rises from 1.3% to about 14%. Correct by 2 for that period only.
- TD-1C CT ratio. Here the changeout log (100:5) is the wrong source. The old multiplier of 40, the reused CTs, the meter programming and the steady load say 200:5. A rule that always trusts the log halves the tenant's bill.
- HM-2A and HM-2B crossed. From May 27 the bakery's load (about 2:30 AM to 10 AM, weekends too) appears on the meter logged to the architects, and the office load on the meter logged to the bakery. Building totals still agree, so no total catches it. Only comparing the load pattern before and after, with the tenants' trades in mind, shows it. The remark about the shared, unlabeled closet supports it. A desk worker cannot prove it, so it is raised with evidence and checked before issue.
- Service reference. The ledger specification ties the reference to the service already open on the lease account. Program 4.7.2 fills it with the meter serial, so a plain serial change would open new services for 14 accounts. Keep the old references.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | June coincident kW for accounts still on DL-16 loggers is read one hour earlier than the bill label. | In alloc\_2026-06.csv, Calder Street kW are about CS-1A 70.4, CS-1B 32.9, CS-2A 11.0, CS-2B 28.3, CS-3A 19.2, CS-CA 12.5 and TD-2B is about 25.8 (each within 0.5). Demand dollars follow: CS-1A about \$1,276.55, CS-1B \$596.20, CS-2B \$513.52. |
| c2 | 10 | HM-3A is corrected for the meter programmed 200:5 on 400:5 CTs, only until June 4. | alloc\_2026-06.csv shows HM-3A at about 14,009 kWh (within 0.5%) and about 49.0 kW. M400 readings are doubled from May 27 to about 1:52 PM on June 4 and taken as they are afterwards. The note tells Billing or Field Services that the meter was misprogrammed. |
| c3 | 7 | TD-1C is not halved to fit the log's 100:5 entry, and the entry is reported as wrong. | TD-1C is about 6,033 kWh and 33.4 kW. The note says the log entry 100:5 is an error: the old multiplier of 40, the M400 programming (200:5), the reused CTs and unchanged load all show 200:5. |
| c4 | 11 | Note reports that the new meters for HM-2A (bakery) and HM-2B (architects) are crossed in the changeout log. | The release note says serials 26119 and 26120 appear exchanged from May 27, gives load-pattern evidence (night and weekend baking load moves from 2A to 2B), states the money at stake (about \$195 each way, 2A too high and 2B too low as logged) and tells Billing to have it verified before those two statements go out. June figures on either assignment are accepted if the note says which was used. |
| c5 | 5 | Meter changeovers and register rollover lose or invent no energy, including the late start at TD-1B. | alloc\_2026-06.csv shows TD-1B about 6,879 kWh, TD-1A about 10,753 kWh, HM-1B about 7,331 kWh and HM-1A about 4,984 kWh, each within 0.3%. |
| c6 | 5 | The June 9 outage at Dye House is handled: late frames placed by meter time, TD-2C marked estimated. | TD-2C is about 17.3 kW (demand about \$323.89) and its D line in LEDGER\_2026-06.txt has Y in position 45, the only Y in the file. Other Dye House kW are about 1A 46.5, 1B 10.1, 1C 33.4, 2A 17.0, CA 12.0. |
| c7 | 10 | The answer to T-231 gives the right corrected charge and both causes. | The note says Kiln Street Ceramics should have been charged \$439.86 demand (about 23.45 kW), not \$1,790.06, an overcharge of \$1,350.20 (within \$3). It names both causes: seven intervals of energy, after a gap in logger readings on May 5, booked into one; and the peak looked up at 2:15 PM logger time, which is standard time, when the bill gives daylight time. |
| c8 | 9 | Note reports that other May accounts, all three sites and earlier summer-time cycles are also wrong. | A table or attachment gives the May demand correction for all 21 accounts (samples: HM-1A +\$380.87, HM-3A +\$347.61, TD-1A +\$382.82, TD-1B -\$216.75, CS-1A +\$391.77, CS-1B -\$259.16), each site netting to zero. The note also says earlier cycles with peaks in daylight time are affected, back to version 4.5.0 in April 2023 or to the twelve-month limit in Exhibit C-7. |
| c9 | 8 | Version 4.8.0 reproduces May exactly, while the corrected rules apply from June. | Running the delivered program on the May readings gives an alloc\_2026-05.csv whose figures and meter references match the issued file on every line (HM-3B still 164.16 kW and \$1,790.06). The old rule is kept by cycle or effective date in configuration or code, and the note explains that May is reproduced as issued, not corrected. |
| c10 | 4 | May corrections are kept out of the June figures and put forward for the owner's written approval. | June accounts total exactly the June bills (\$14,075.08 HM, \$13,301.75 TD, \$12,139.23 CS) with no May credit mixed in. The note says the May statement is not reissued and that corrections go on a later statement as separate adjustments once the owner approves in writing (Exhibit C-7). |
| c11 | 6 | LEDGER\_2026-06.txt meets the version 3 layout on every checkable field. | 65 records of 120 characters with CR LF; 63 D records; trailer amount 0000003951606 and account hash 2522055192; period 20260513 to 20260611; codes in the order E, D, C with accounts ascending; the coffee roaster appears as TRES RIOS COFFEE ROASTER (24 characters, no accents). |
| c12 | 5 | Ledger service references stay as the old eight-character references after the meter change. | Every D record carries the reference in the issued May ledger file, such as E7712043 for HM-1A and E7714423 for TD-1A, although the physical meters are now M400s. |
| c13 | 5 | Run time is under a minute, --site works, and a missing bill stops the run with no output. | A June run and a May run each finish in under 60 seconds. `run.py --site HM` completes. With the CS 2026-06 row removed from conf/bills.csv the run ends in an error naming Calder Street or CS and leaves no new allocation or ledger file. |
| c14 | 5 | The next changeover can be entered as configuration, and the new behavior is covered by tests. | Meter history (point, serial, dates, opening and closing readings, CT ratios) sits in configuration or an input table, with no serial number, site or date of one case written into program logic. Delivered tests pass and cover at least the M400 frame (checksum and both word orders), a gap, and a changeover. |

Fatal mistakes:

- The delivered program does not run, or the June files handed over were not produced by it and cannot be reproduced from it.
- June account charges do not add up to the utility bill for each building.
- The May figures are changed or reissued as if the correction had already been approved, without saying so.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
