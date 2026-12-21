# Build the tank reconciliation program

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Computer Programmers](../README.md) › demanding assignment for O\*NET task 1270

> **O\*NET task:** Write, update, and maintain computer programs or software packages to handle specific jobs such as tracking inventory, storing or retrieving data, or controlling other equipment.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write a program that reconciles fuel in 29 underground tanks, run it for three months, and tell the compliance manager which tanks need action. |
|:---|:---|
| Employer (invented) | Plateau Creek Oil Company, Grand Junction, CO |
| To hand over | Python program with SQLite database, three Excel workbooks and a two-page Word memo |
| Time a person needs from scratch | **42 hours** (three estimates: 42, 42, 50) |
| Left for a person after the AI | **1 hour 45 minutes**, so 95.8% of a person's time is saved (three judges: 1 hour 35 minutes, 1 hour 45 minutes, 1 hour 52 minutes) |
| Mistakes that matter | **4**, and 2 harmless slips |
| The AI worked for | 19 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Debra George, Director of Information Systems  
> **To:** Christopher Reyes, Programmer  
> **Cc:** Marvin Gonzales, Fuel Compliance Manager  
> **Date:** Monday, July 6, 2026  
> **Subject:** Tank reconciliation program, TR-114
>
> Christopher,
>
> I am assigning you the tank reconciliation program. The old Excel tank sheets were retired on March 31, and we have had no reconciliation for any of our nine sites since then. Mr. Gonzales needs the second quarter completed and a program that will carry on from July without further work from us.
>
> The requirements are in TR-114, which is attached with the April to June console polls, pump totals, bills of lading, tank master, tank charts and service log. I have also included last week's email from Mr. Gonzales, Mr. Lawrence and Ms. Ortega, as it bears on what they expect to learn.
>
> Please deliver the following by noon on Friday, July 10:
>
> 1. **The program.** A folder named `tankrec` containing the Python source, the SQLite database loaded with the second quarter, and the corrections you entered. Include a short `README.txt` that tells the server operator how to run it. Put any corrections in the database through the program, as section 5 of TR-114 describes.
> 2. **Three monthly workbooks** in Excel, for April, May and June 2026, produced by the program. Leave all three months open. Mr. Gonzales will close them himself after his review.
> 3. **A memorandum to Mr. Gonzales** in Word, no more than two pages. It should tell him which tanks need action, what should be done and how soon, and the evidence for each. He should also learn from it which figures rest on a correction or a judgment of yours. He knows fuel and tanks well but does not read code.
>
> Mr. Gonzales intends to decide on the basis of your memorandum whether to contact the state, and Ms. Choi will use the June 30 quantities for the quarter. If the records do not support a firm conclusion on some point, please say so plainly and state what would settle it.
>
> The supplied files are the complete record. Please do not alter them.
>
> Thank you for your attention to this.
>
> Debra George  
> Director of Information Systems  
> Plateau Creek Oil Company  
> Grand Junction, Colorado

Files that came with it ([all of them as text](inputs-as-text.md)):

- [TR-114\_tankrec\_specification.docx](inputs/TR-114_tankrec_specification.docx) · Word document, 39 KB
- [atg\_polls\_2026Q2.zip](inputs/atg_polls_2026Q2.zip) · ZIP archive, 741 KB
- [bol\_lines\_2026Q2.csv](inputs/bol_lines_2026Q2.csv) · CSV table, 89 KB
- [email\_second\_quarter\_tanks.eml](inputs/email_second_quarter_tanks.eml) · email, 2 KB
- [pump\_totals\_2026Q2.csv](inputs/pump_totals_2026Q2.csv) · CSV table, 394 KB
- [service\_log\_2026Q2.xlsx](inputs/service_log_2026Q2.xlsx) · Excel workbook, 8 KB
- [site\_tank\_master.xlsx](inputs/site_tank_master.xlsx) · Excel workbook, 9 KB
- [tank\_charts.csv](inputs/tank_charts.csv) · CSV table, 42 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Memo\_Gonzales\_Q2\_tanks.docx](output/Memo_Gonzales_Q2_tanks.docx) · Word document, 98 KB
- [tankrec/corrections\_2026Q2.csv](output/tankrec/corrections_2026Q2.csv) · CSV table, 5 KB
- [tankrec/README.txt](output/tankrec/README.txt) · text, 4 KB
- [tankrec/run\_nightly.cmd](output/tankrec/run_nightly.cmd) · CMD file, 1 KB
- [tankrec/tankrec.db](output/tankrec/tankrec.db) · SQLite database, 2.7 MB
- [tankrec/tankrec.py](output/tankrec/tankrec.py) · Python code, 10 KB
- [tankrec/tests/test\_tankrec.py](output/tankrec/tests/test_tankrec.py) · Python code, 12 KB
- [tankrec/tr\_calc.py](output/tankrec/tr_calc.py) · Python code, 39 KB
- [tankrec/tr\_correct.py](output/tankrec/tr_correct.py) · Python code, 7 KB
- [tankrec/tr\_db.py](output/tankrec/tr_db.py) · Python code, 4 KB
- [tankrec/tr\_load.py](output/tankrec/tr_load.py) · Python code, 13 KB
- [tankrec/tr\_report.py](output/tankrec/tr_report.py) · Python code, 9 KB
- [tankrec\_2026-04.xlsx](output/tankrec_2026-04.xlsx) · Excel workbook, 63 KB
- [tankrec\_2026-05.xlsx](output/tankrec_2026-05.xlsx) · Excel workbook, 67 KB
- [tankrec\_2026-06.xlsx](output/tankrec_2026-06.xlsx) · Excel workbook, 64 KB

Memo\_Gonzales\_Q2\_tanks.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Memo_Gonzales_Q2_tanks.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Memo_Gonzales_Q2_tanks.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Debra,
>
> The program, the three monthly workbooks and the memorandum to Mr. Gonzales are finished. Please get the memorandum to him today, because one tank should not wait until Friday.
>
> **What the quarter shows**
> - **Palisade Tank 1 (unleaded 85) is probably leaking.** It passed the monthly test all three months. But it lost 123 gallons in ten days in June while the pumps were locked, and the two tanks beside it held steady. I recommend he stop using it and call the state today.
> - **The Fruita diesel shortage points to meters, not a leak.** It fails the test in May and June. The meter errors found on four truck lanes on June 22 account for the shortage, and it stopped once they were adjusted. A full July is needed to be sure.
> - **Montrose has no extra diesel.** The console was set up after the May storm as a 15,000-gallon tank, and the tank holds 12,000. Drivers are being shown more room than there is, so this should be fixed before the next delivery.
> - **For Ms. Choi, the tanks held 153,841 net gallons on June 30.** Another 74,659 gallons were loaded that evening but not yet dropped, so they are not in that figure. She needs to decide whether we owned them at quarter end.
>
> **About the program**
> - **State of the records:** All three months are open. I entered 19 corrections through the program; the source files are unchanged.
> - **Additions to TR-114:** I added commands to enter, list and withdraw corrections, and one for the nightly run. The program also flags any tank that loses fuel while nothing is being sold.
> - **Setup:** The operator must set two folder paths in `run_nightly.cmd`. I tested on Linux, not on the office Windows server, so the first nightly run should be watched.
>
> **Please note**
> - I worked from my understanding of the federal tank rules and did not have Colorado's. Mr. Gonzales should confirm the reporting deadlines.
> - This computer's clock reads December 2026, so the load times stored in the database show that date. I dated the memorandum and corrections July 6.
>
> Everything is in `output/`:
> - `Memo_Gonzales_Q2_tanks.docx`
> - `tankrec_2026-04.xlsx`
> - `tankrec_2026-05.xlsx`
> - `tankrec_2026-06.xlsx`
> - `tankrec/` (start with `README.txt`)

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **1 hour 35 minutes**. The quarter's figures and main findings hold up. But the memo underplays a possible state report on Fruita, and the unattended program can drop a real delivery, miss stopped readings or crash on one bad file.
  - Put telling the state about Fruita diesel in the memo's opening and action table, and say that two failed months running normally trigger a report. (10 minutes)
  - Change the program so a delivery whose bill differs widely from the tank console is still counted at the bill's gallons and flagged, then test it and recheck all three months. (45 minutes)
  - Make the nightly run report failure when tank readings stop arriving, and correct the operator's instructions to say what to do. (15 minutes)
  - Make the nightly run reject a damaged zip file by name and carry on with the other files and workbooks, and add a test. (10 minutes)
  - Correct the memo's Fruita loss rate: April's loss grew gradually, averaging about 98 gallons a day, and was well below what the June meter errors predict. (15 minutes)
- **1 hour 45 minutes** (counts). The quarter's figures and main findings are sound. But the memo underplays reporting Fruita to the state, and the unattended program can drop a real delivery or report success when no readings arrive.
  - Put reporting Fruita diesel to the state in the memo's opening and action table, saying that two failed months in a row normally trigger a report. (15 minutes)
  - Change the program so a bill that differs from the tank console's figure is still counted and flagged, not dropped, then test it and confirm the quarter's figures hold. (45 minutes)
  - Make the nightly run signal failure when tank readings stop arriving, and change the operator instructions to say what to do. (15 minutes)
  - Correct the memo's Fruita daily loss for April, and disclose that the meter errors would predict far more April loss than the records show. (20 minutes)
  - Make the nightly run reject and name a damaged zip file, then carry on loading the other files and writing the workbooks. (10 minutes)
- **1 hour 52 minutes**. The main findings, June 30 quantities and workbooks are sound. But the unattended program can drop real deliveries or hide missing readings, and the memo buries the advice to report Fruita, the decision it was written for.
  - Change the program so a delivery whose bill differs noticeably from the tank console is still counted and flagged, instead of dropped, which can falsely fail a tank; then test it. (60 minutes)
  - In the memo, put telling the state about Fruita in the opening and action table, saying that two failed months running normally trigger a report. (12 minutes)
  - Make the nightly run signal failure when tank readings stop arriving, and change the operator's instructions to say what to do. (15 minutes)
  - Make the nightly run reject a damaged zip file by name and carry on loading the other files and writing the workbooks. (10 minutes)
  - Correct the memo's Fruita loss rate: April's shortage grew gradually, averaging about 98 gallons a day, and was smaller than the June meter errors would predict. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. When a bill's gallons differ from the tank console's by more than about 400 gallons or 8%, the program drops the whole delivery. A 500-gallon revision to a Clifton bill showed as a 4,854-gallon change and a false Fail. It should count the bill and flag the difference. *(does not work)*
2. If tank readings stop arriving, the unattended nightly run still reports success (exit code 0), even with the last reading 165 days old. It logs only a warning, which the README tells the operator to leave to others. It should signal a failure. *(does not work)*
3. The advice to tell the state about Fruita is only the last sentence of a page 2 bullet. The opening and action table leave it out, and the memo never says two failed months running normally trigger a report. It belongs in the action table. *(reasoning or advice)*
4. A zip file with damaged contents crashes the nightly run. Pump totals and bills are not loaded, no workbooks are written, and the error line does not name the bad file. It should reject that file and carry on. *(does not work)*

Slips that would do no harm:

1. The memo says Fruita lost about 175 gallons a day before the repair. April's loss grew gradually and averaged about 98. The June meter errors would predict about 3,700 gallons for April against 2,066 missing, and the memo does not disclose this mismatch. *(reasoning or advice)*
2. The memo credits 5,526 gallons of May over-delivery to truck lanes 11 to 14. That figure includes lanes 15 and 16; the four lanes alone give about 5,475. The conclusion does not change. *(fact or figure)*

The verdict: The quarter's figures are right, and the memo correctly finds the probable Palisade leak, the faulty Fruita meters and the Montrose console error. But the program drops whole deliveries when a bill is mis-keyed, reports success when data stops, and the memo buries its Fruita reporting advice.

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
| What it does best | It finds the probable Palisade leak that the monthly test hid, and shows the Fruita shortage fits bad meters, with clear evidence for both. | It finds the probable Palisade leak behind three passing monthly tests and proves it with ten days of locked-pump readings. | It finds the probable Palisade leak behind three passing months and traces the Fruita and Montrose discrepancies to bad meters and a wrong console setting. |
| What holds it back | The unattended nightly run reports success when tank readings stop, crashes on a damaged zip, and drops deliveries whose bill and console gallons disagree. | The unattended nightly run mishandles bad input: it reports success when tank readings stop, and drops deliveries whose bill and console gallons disagree. | The unattended program can drop a real delivery when a bill differs from the console, and it reports success when tank readings stop arriving. |
| Why this grade | The quarter's figures hold up, the program runs, and the memo leads the manager to the right tank. The nightly-run faults need fixing soon, but most programmers would have missed more, including the hidden leak. | The quarter's figures hold up, the hidden leak, meter errors and wrong tank size are all explained, and the memo supports a decision. The nightly program needs hardening, but most programmers would miss more than this. | The quarter's figures hold up and the memo sends the manager to the tank that matters, which many would miss. The nightly program needs fixes for unusual inputs, but most programmers' first delivery would have similar gaps. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Reloaded the inputs and the 19 corrections into a fresh database and re-ran all three months: every Summary, Daily and Exceptions cell matches the submitted workbooks
- Unit tests: 11 run, all pass
- Limits (1.0% of sales + 130 gal), Fruita T3+T4 paired by the siphon bar, 87 blend split, rollovers, VOID line, repeated lines, rev 1 bills, late polls and month-end bills: correct for the Q2 data
- June 30 quantities by product (153,841 in tanks; 74,659 loaded on 12 bills): re-added, correct
- Palisade idle loss (1,899 to 1,776; T2 -6, T3 +10) and the 317/87/320 meter arithmetic: correct
- Montrose console figures (13,029 on May 16; 6,347 ullage; 6,873 from chart): confirmed in the polls
- Fruita lane errors applied to totalizers: May about 5,540 gal (memo 5,526), June 1-21 about 3,810, but April 10-30 about 3,710 against 2,118 actually short
- Loaded April, May and June as separate files, closed April and May, then loaded late bills: closed figures held and the differences were reported tank by tank
- Loaded Q2 without the rev 1 of bill SLC90821374: the whole bill fell out of receipts and Rifle T1 showed a false Fail
- Ran nightly with nothing new and the latest poll 165 days old: exit code 0
- Memo is two pages and legible; the workbook pages viewed are legible

Inspector 2:

- Read TR-114, the email, the service log and the tank master. Worked out the main answers (Palisade T1 loss, Fruita meters, Montrose tank size, misrouted bill, storm delivery, head change, transfer) before comparing. All were found and handled in the work.
- Rebuilt the database from inputs/ and re-entered the 19 corrections. All three workbooks came out cell for cell the same as those handed in.
- Ran the supplied unit tests: 11 of 11 passed.
- Recomputed net against gross and temperature on every bill. The only line out is rev 0 of SLC90821374, which rev 1 replaces. Revisions, the VOID line and double-keyed lines are handled correctly.
- Palisade T1 idle period: 1,899 to 1,776 gal (-123), T2 -6, T3 +10. With the -3 cu in meter error removed: April +1, May -87, June -320. The memo is right.
- Fruita T3+T4: monthly variances -2,118, -5,460 and -3,843 and their limits are right, and the tanks are 7 gal short after June 22. The 5,526 gal figure is for six lanes, not four.
- Montrose T3: the console total changes from 12,000 to 15,000 on May 12. The 13,029 gal reading, the 6,347 and about 5,080 gal of room, and the 6,873 gal June 30 figure are all confirmed.
- June 30 table: every product total, the 153,841 gal in tanks and the 74,659 gal on 12 bills add up.
- Simulated July files, closing April to June, and a late revised bill. Closed figures stayed fixed and the difference was reported in the July workbook.
- Ran nightly with no new files and stale polls, with pump totals but no polls, with a truncated zip, and with a corrupted zip. The stale-data runs ended with exit code 0. The corrupted zip aborted the whole run.
- Looked at both memo pages and sample workbook pages. The memo is two pages and legible, with nothing overlapping.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. METHOD. For each tank and month: book = opening + receipts - sales + other; variance = physical - book; all in gallons at 60 °F. Opening and closing physical = console TC VOLUME on the last day. Receipts = net\_gal\_60 from the bill file after removing VOID lines and exact repeats and keeping the highest rev, dated by matching each line to the console delivery at the same site and product that follows load\_dt. Sales = totalizer differences (turnover at 1,000,000) times the tank's TC VOLUME / VOLUME ratio. Limit = 1.0% of gallons pumped + 130. Using the opening, closing or average ratio for the day moves no result by more than about 20 gallons.
   - The work **agrees**
2. EXPECTED RESULTS BY TANK (gallons at 60 °F).<br>01 T1 85: Apr sales 118,602, physical 6,491, variance -31, limit 1,316 Pass; May sales 129,117, physical 7,107, variance +53, limit 1,421 Pass; Jun sales 125,540, physical 6,169, variance +76, limit 1,385 Pass<br>01 T2 91: Apr sales 24,342, physical 5,262, variance +29, limit 373 Pass; May sales 25,918, physical 6,191, variance +9, limit 389 Pass; Jun sales 25,090, physical 4,242, variance +16, limit 381 Pass<br>01 T3 diesel: Apr sales 39,904, physical 3,503, variance +32, limit 529 Pass; May sales 42,141, physical 3,573, variance +23, limit 551 Pass; Jun sales 41,830, physical 4,596, variance +22, limit 548 Pass<br>02 T1 85: Apr sales 101,411, physical 7,046, variance +65, limit 1,144 Pass; May sales 109,130, physical 7,474, variance +36, limit 1,221 Pass; Jun sales 109,674, physical 6,608, variance +88, limit 1,227 Pass<br>02 T2 91: Apr sales 18,795, physical 3,856, variance +20, limit 318 Pass; May sales 20,209, physical 4,615, variance -6, limit 332 Pass; Jun sales 20,343, physical 3,812, variance +11, limit 333 Pass<br>02 T3 diesel: Apr sales 25,380, physical 4,518, variance -5, limit 384 Pass; May sales 26,204, physical 5,879, variance -12, limit 392 Pass; Jun sales 25,629, physical 7,760, variance -14, limit 386 Pass<br>03 T1 85: Apr sales 123,194, physical 8,476, variance -25, limit 1,362 Pass; May sales 133,289, physical 9,369, variance +52, limit 1,463 Pass; Jun sales 131,604, physical 8,553, variance +78, limit 1,446 Pass<br>03 T2 91: Apr sales 24,855, physical 3,470, variance -1, limit 379 Pass; May sales 26,331, physical 5,102, variance -5, limit 393 Pass; Jun sales 26,820, physical 5,839, variance +25, limit 398 Pass<br>03 T3/T4 diesel: Apr sales 256,270, physical 13,435, variance -2,100, limit 2,693 Pass; May sales 268,900, physical 17,261, variance -5,453, limit 2,819 FAIL; Jun sales 264,198, physical 9,833, variance -3,834, limit 2,772 FAIL<br>03 T5 dyed: Apr sales 10,720, physical 5,111, variance -9, limit 237 Pass; May sales 11,249, physical 7,934, variance -7, limit 242 Pass; Jun sales 11,234, physical 4,833, variance +6, limit 242 Pass<br>04 T1 85: Apr sales 121,845, physical 6,172, variance +332, limit 1,348 Pass; May sales 129,703, physical 6,812, variance +258, limit 1,427 Pass; Jun sales 85,523, physical 6,163, variance -83, limit 985 Pass<br>04 T2 91: Apr sales 22,905, physical 4,518, variance +23, limit 359 Pass; May sales 23,643, physical 3,794, variance +27, limit 366 Pass; Jun sales 16,049, physical 2,840, variance +5, limit 290 Pass<br>04 T3 diesel: Apr sales 27,738, physical 5,967, variance +17, limit 407 Pass; May sales 29,600, physical 4,901, variance +28, limit 426 Pass; Jun sales 19,516, physical 3,659, variance +11, limit 325 Pass<br>05 T1 85: Apr sales 84,166, physical 4,838, variance +98, limit 972 Pass; May sales 87,374, physical 8,087, variance +40, limit 1,004 Pass; Jun sales 88,625, physical 7,410, variance +72, limit 1,016 Pass<br>05 T2 87: Apr sales 15,652, physical 4,140, variance +2, limit 287 Pass; May sales 17,471, physical 5,086, variance -14, limit 305 Pass; Jun sales 17,211, physical 5,265, variance -2, limit 302 Pass<br>05 T3 91: Apr sales 13,152, physical 5,784, variance -18, limit 262 Pass; May sales 14,352, physical 3,759, variance +13, limit 274 Pass; Jun sales 14,176, physical 3,694, variance -7, limit 272 Pass<br>05 T4 diesel: Apr sales 33,023, physical 3,372, variance -1, limit 460 Pass; May sales 36,812, physical 7,544, variance +22, limit 498 Pass; Jun sales 35,705, physical 3,903, variance +14, limit 487 Pass<br>06 T1 85: Apr sales 80,416, physical 5,748, variance +1, limit 934 Pass; May sales 85,237, physical 6,016, variance +29, limit 982 Pass; Jun sales 86,068, physical 5,669, variance +43, limit 991 Pass<br>06 T2 91: Apr sales 14,313, physical 3,325, variance -3, limit 273 Pass; May sales 15,534, physical 2,616, variance +5, limit 285 Pass; Jun sales 15,126, physical 2,525, variance -5, limit 281 Pass<br>06 T3 diesel: Apr sales 29,044, physical 4,868, variance +10, limit 420 Pass; May sales 29,393, physical 6,827, variance +10, limit 424 Pass; Jun sales 29,384, physical 4,798, variance +12, limit 424 Pass<br>07 T1 85: Apr sales 136,681, physical 8,019, variance -4, limit 1,497 Pass; May sales 145,714, physical 8,731, variance +45, limit 1,587 Pass; Jun sales 144,573, physical 8,435, variance +62, limit 1,576 Pass<br>07 T2 91: Apr sales 30,012, physical 3,939, variance +0, limit 430 Pass; May sales 31,935, physical 4,846, variance -3, limit 449 Pass; Jun sales 31,449, physical 2,602, variance +3, limit 444 Pass<br>07 T3 diesel: Apr sales 46,300, physical 7,252, variance -5, limit 593 Pass; May sales 48,844, physical 3,608, variance -17, limit 618 Pass; Jun sales 48,261, physical 6,872, variance +6, limit 613 Pass<br>08 T1 diesel: Apr sales 64,837, physical 3,621, variance -7, limit 778 Pass; May sales 69,416, physical 8,691, variance +14, limit 824 Pass; Jun sales 66,728, physical 7,402, variance +27, limit 797 Pass<br>08 T2 dyed: Apr sales 7,003, physical 4,050, variance +3, limit 200 Pass; May sales 7,510, physical 5,441, variance -3, limit 205 Pass; Jun sales 7,756, physical 7,019, variance -14, limit 208 Pass<br>08 T3 85: Apr sales 21,525, physical 5,916, variance +26, limit 345 Pass; May sales 22,973, physical 4,803, variance -2, limit 360 Pass; Jun sales 22,917, physical 3,880, variance -14, limit 359 Pass<br>09 T1 diesel: Apr sales 45,624, physical 3,134, variance -13, limit 586 Pass; May sales 47,971, physical 7,419, variance -63, limit 610 Pass; Jun sales 48,108, physical 3,870, variance -48, limit 611 Pass<br>09 T2 dyed: Apr sales 9,136, physical 4,128, variance -1, limit 221 Pass; May sales 10,004, physical 3,261, variance +13, limit 230 Pass; Jun sales 9,699, physical 5,589, variance +11, limit 227 Pass
   - The work **agrees**
3. ONLY FAILURES after correct treatment: 03 T3/T4 in May and June.
   - The work **agrees**
4. FRUITA 03 T3/T4. Shortages of 2,100 + 5,453 + 3,834 total about 11,400 gallons for the quarter. Filters on lanes 11-14 were changed April 9 and the error grew after that. As-found errors of +31, +28, +35 and +26 cubic inches in 5 gallons (1,155 cubic inches) mean customers received 2.3% to 3.0% more than the meter showed. Times metered gallons: about 5,540 for May (shortage 5,453) and 4,000 for June 1-22 (shortage 3,828). April gives about 5,240 against 2,100 because the error was still building. June 23-30 variance is about -7 gallons on 71,800 sold. Under 40 CFR 280.50, two failed months of inventory control would ordinarily have to be reported, but not where the investigation shows that no release occurred: here the meters were found defective, were corrected, and the later readings are clean. Full credit also for advising a precautionary call to the state or a tightness test at Fruita, as long as the meters are named as the cause and Palisade comes first.
   - The work **differs, and the work is wrong**: Cause and totals agree, but the memo omits that April does not fit and gives 175 a day throughout.
5. PALISADE 04 T1. Monthly variances are +332, +258 and -83, all far inside the limits. Daily variances June 8-17 total about -123 (T2 about -6, T3 about +10). 123 gallons in 240 hours is 0.5 gallon an hour; the usual monthly leak-test standard is 0.2. The pumps were locked off, which points to the tank more than the pressurized line. On the uncorrected VOLUME column the loss is about 128 gallons and T2 falls about 14, so the comparison still holds. April 1 to May 20 totals about +560 (+11 a day, 0.27% of sales, matching the -3 cubic inch meters). May 21 to June 7 totals about +32, and June 18-30 about +38, where +200 and +140 would be expected. The evidence makes it a suspected release, not a proven one; a tightness test would settle it. The tank is single-wall steel from 1996.
   - The work **agrees**
6. MONTROSE 07 T3. Ticket of May 12: tank set-up re-keyed from a cabinet sheet. From that day VOLUME + ULLAGE = 15,000, while the tank master says 12,000. Example: May 13 height 81.43 in. is reported as 10,837 gallons; the tank 3 chart gives about 8,670. Because both tanks are 120 inches across, multiplying by 12,000/15,000 gives the same answer and is acceptable.
   - The work **agrees**
7. BILL GJ451740. 4,504 gross, 4,444 net, regular, loaded at Grand Junction June 15 at 1:46 PM, keyed to site 06.
   - The work **agrees**
8. OTHER EVENTS. Dispenser 3 at 01 was replaced June 11 (final and starting totals are in the ticket). Meter-test fuel was put back at 04 (April 14), 02 (May 6), 05 (June 3) and 03 (June 22, 280 gallons). The 50 gallons run at 08 on May 20 were not put back and need no entry. 1,150 gross gallons of dyed diesel moved from 08 T2 to 09 T2 on May 27. Two 07 deliveries on the bill SLC90819704 (about 4 AM May 12) have no console delivery record because the storm erased it; the tank levels confirm them.
   - The work **agrees**
9. PROGRAM TESTS. Work on copies of the delivered folder and the supplied inputs. Test A (repeat): run load on the supplied files again, then report 2026-06. The Summary is identical to the one delivered. Test B (order): make two new databases with --db. Load the first with all files together. Load the second in two steps: first a folder without the atg\_polls zip, then a folder with only that zip. The two June reports agree with each other. They need not match the delivered ones, since a new database holds no corrections. If the program needs tanks or charts entered first, follow the README. Test C (damage): cut the atg\_polls zip in half, or save a text file under that name, and load it. The program gives a clear message and a nonzero exit code, and the June report is unchanged. Test D (close): run close 2026-06. Put a file named bol\_lines\_202607.csv in an empty folder with the same header line as the supplied bill file and this line (including the final comma): 'GJ452213,1,06/19/2026 11:42,GJ,02,ULSD #2 CLEAR,4397,78.9,37.5,4354,T-22,BT,07/08/2026,'. Load that folder and run report 2026-06 (and 2026-07 if the first does not mention it). It lowers one June receipt at 02 T3 by 500 gallons, so June would have moved from about -14 to about +486.
   - The work **differs, and the work is wrong**: Repeat, order and damage tests pass. The closed-month test reports a 4,854 gallon change instead of 500.
10. ACCEPTABLE ALTERNATIVES. Showing uncorrected and corrected results side by side is fine if the corrected ones are the result of record. Sales may be shown net of returned test fuel if the variance agrees. The sign and wording may differ if clear.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Units: console and bills give gallons at 60 °F, but pump totals are uncompensated and no file says so. A professional converts them with the tank temperature ratio (pump totals, polls, TR-114 rule 4.3, trade knowledge).
- Blending: the tank master says 87 is made from the 85 and 91 tanks but gives no ratio. A professional derives 2/3 and 1/3 from the octane numbers and confirms it because both tanks then balance.
- Fruita diesel: two failed months look like a leak, and the email expects one. The siphon note in the tank master, the June 22 ticket and the lane totals together show that worn or disturbed meters gave the fuel away.
- Palisade T1: passes every month, and the email says nothing is wrong there. The closure days show a steady loss, hidden by slow meters (April 14 ticket), while the automatic leak test is out of service (April 28 ticket).
- Montrose T3: the console was re-keyed on May 12 with the wrong tank size, so its volumes are 25% high. Found by comparing volume plus ullage with the tank master, and fixed from height and the tank chart.
- Receipts: the bill file has no drop time, loads cross all three month ends, and one bill is keyed to the wrong site. A professional matches bills to the console delivery reports by time, site and product.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | Pump gallons are converted to 60 °F before they are used as sales. | June sales for the regular tank (T1) are about 125,540 at site 01, 109,674 at 02, 131,604 at 03 and 88,625 at 05, each within 250. US fuel dispensers are not temperature compensated, so totalizer gallons must be multiplied by that tank's TC VOLUME / VOLUME ratio, or an equivalent correction factor. |
| c2 | 7 | Blended 87 sales are split two-thirds to the 85 tank and one-third to the 91 tank. | The program or README shows 2/3 and 1/3 (66.7/33.3) at sites 01, 02, 03, 04, 06 and 07, and charges 87 wholly to T2 at site 05. The T2 premium variance at 01, 02, 04 and 07 is within 60 gallons of zero in all three months. The ratio comes from linear octane blending: (91-87)/(91-85) = 2/3. |
| c3 | 7 | Fruita diesel T3 and T4 are reconciled as one siphoned system, failing May and June. | One row for site 03 T3/T4. Variance about -2,100 April (Pass), -5,453 May (Fail), -3,834 June (Fail), each within 120. Limits about 2,693, 2,819 and 2,772, within 20, which is 1.0% of gallons pumped plus 130. The failures are left to stand and not corrected away. |
| c4 | 9 | The memo attributes the Fruita diesel shortage to truck-lane meters, and proves it with figures. | Says the fuel was given away through lanes 11 to 14, not leaked. Must include both proofs: (a) ticket of June 22 as-found errors (+26 to +35 cubic inches per 5 gallons, about 2.3% to 3.0%) times gallons pumped gives about 5,500 for May against a 5,453 shortage (or June 1-22 about 4,000 against 3,828); (b) after the June 22 adjustment the variance is near zero (about -7 gallons over June 23-30). |
| c5 | 12 | The memo identifies Palisade (04) T1 regular as the probable leak, although it passes every month. | Names site 04 tank 1 and cites the June 8-17 closure: no sales or deliveries, yet the tank lost about 123 gallons at 60 °F in 10 days (accept 105 to 140), about 12 gallons a day or 0.5 gallon an hour, while T2 (-6) and T3 (+10) stayed flat. |
| c6 | 6 | The memo explains why the Palisade loss is hidden in the monthly figures, and when it began. | Both points: (a) the April 14 ticket shows 85 and 87 meters at -3 cubic inches per 5 gallons, about 0.26%, which makes a paper gain of about 10 gallons a day that offsets the loss; (b) the tank ran about +11 gallons a day until about May 20 and about zero after it (accept May 15 to 31). |
| c7 | 8 | The memo puts Palisade first and gives the correct urgent action for a suspected release. | All of: contact the Colorado Division of Oil and Public Safety within 24 hours; arrange a tank and line tightness test within about 7 days; stop using the tank or empty it meanwhile; note that the console leak test (SLD) at Palisade has been out since April 27-28, so there is no other leak test to rely on. |
| c8 | 8 | Montrose (07) T3 volumes are recomputed from height after the May 12 console set-up error. | Finds that the console was set up as a 15,000-gallon tank when the tank is 12,000 (VOLUME + ULLAGE = 15,000), and corrects readings from May 12 on with the tank chart. Variance about -17 May and +6 June, within 50. June 30 physical about 6,872, within 40. Tells Mr. Gonzales to have the console set right. |
| c9 | 6 | Bill GJ451740 is moved from Delta (06) to Montrose (07), with the evidence stated. | The 4,444 net gallons of regular loaded June 15 are charged to 07 T1. June variance about +43 at 06 T1 and +62 at 07 T1, each within 75. Evidence: the Montrose console shows a delivery at about 4:18 PM on June 15 with no bill, and Delta shows no delivery. |
| c10 | 7 | Loads are counted in the month the fuel was dropped, not loaded or keyed. | All three month ends are right. The 17 bill lines loaded on the evening of June 30 (74,659 net gallons) are left out of June and listed as not yet received. June variances are within 75 at 04 T2, 04 T3, 05 T4, 07 T2, 07 T3 and 09 T1, and May within 75 at 08 T1. |
| c11 | 5 | The remaining monthly variances agree with the table in the answers. | At least 80 of the 84 tank-months fall within tolerance: 75 gallons for regular (85) tanks, 120 for Fruita diesel, 50 for the rest. This covers the meter turnover at 02 and 06, the replaced dispenser at 01, the test fuel put back, the dyed diesel transfer on May 27, and revised bills. |
| c12 | 6 | Repeated, out-of-order and damaged files do not spoil the stored history. | Run tests A, B and C in the answers. All three behave as described there. |
| c13 | 5 | A closed month keeps its figures, and later changes are reported as a difference. | Run test D in the answers. June at 02 T3 still shows the original variance (about -14) after the revised bill is loaded, and the next report states a 500-gallon difference for that tank. |
| c14 | 5 | Corrections are stored as data with reason and evidence, not written into the code. | A corrections table in the database holds the old value, new value, reason, evidence, who and when, and covers GJ451740, Montrose T3, the 01 dispenser swap, the transfer and the returned test fuel. A search of the source for GJ451740, 1150, 2026-05-12 and 306852 finds no processing logic that depends on them. Affected Summary rows are marked Y. |

Fatal mistakes:

- The program does not run, or the workbooks were plainly not produced by it.
- Variances are forced to zero with unexplained balancing entries, or supplied records are altered without disclosure.
- The memo tells Mr. Gonzales that Fruita diesel is a confirmed leak to report or shut down, and says nothing is wrong at Palisade.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
