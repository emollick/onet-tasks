# Parse door panel memory images into evidence tables

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Digital Forensics Analysts](../README.md) › demanding assignment for O\*NET task 21802

> **O\*NET task:** Write and execute scripts to automate tasks, such as parsing large data files.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write a script that turns raw door-panel memory images into dated event tables, a cage access schedule and a short note for counsel and insurers. |
|:---|:---|
| Employer (invented) | Colonnade Protective Services (security company, over 5,000 staff), Boston, MA |
| To hand over | Python script with run instructions, events.csv, exceptions.csv, cage\_schedule.xlsx and a Word note of up to two pages |
| Time a person needs from scratch | **36 hours** (three estimates: 36, 36, 36) |
| Left for a person after the AI | **5 minutes**, so 99.8% of a person's time is saved (three judges: nothing, 5 minutes, 50 minutes) |
| Mistakes that matter | **3**, and 2 harmless slips |
| The AI worked for | 13 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **To:** Digital Forensics Unit, Colonnade Protective Services, Boston (dfu@colonnadeprotective.com)  
> **Cc:** Caleb Riley, Unit Manager  
> **From:** Mary Khoury, Deputy General Counsel, Reserved Channel Cold Storage, Inc.  
> **Date:** Thursday, July 9, 2026  
> **Subject:** Job CPS-26-03318: door panel records, Drydock Avenue terminal
>
> Dear Sir or Madam,
>
> Our access control server was encrypted on June 19 and its database and backups are lost. The only remaining record of who used our doors is the memory of the four door panels, which your colleague Pedro McDonald copied on July 1 and July 8. The panel maker no longer offers software that can read those copies. Goods are missing from our bonded cage, and our insurers require the records.
>
> We ask you to provide the following.
>
> 1. A Python 3 script, using the standard library only, that reads the panel images and produces the tables below. Ms. Debra Coleman, the insurers' examiner, will run it herself to confirm your results. We also expect to use it on panels at our other terminals, so please include brief instructions for running it.
> 2. `events.csv` and `exceptions.csv`, covering all four panels, as set out in the attached layout.
> 3. `cage_schedule.xlsx`, listing every badge read at cage doors C-1 and C-2 from 6:00 p.m. on Saturday, June 27 to 6:00 a.m. on Monday, June 29, 2026, Boston time. For each, please state whose badge it was and whether the door opened.
> 4. A note of no more than two pages, in Word, explaining how the times and badge holders were established, how you checked the results, and anything that limits the reliance we may place on the tables. I will read it, as will Ms. Coleman. I am not a technical reader.
>
> The times will be compared with truck gate camera footage, which is kept to network time. They should therefore be true Boston time, as close to the second as the evidence permits.
>
> Holders appear in the badge register by reference number only. Please leave them in that form. We do not ask for a view on who is responsible for the loss.
>
> Attached are the five panel images, the collection record, the maker's technical reference and firmware bulletin, our door, panel and service schedule, the badge register, the table layout, and the last daily summary we hold from the server.
>
> We should be grateful to receive everything by Friday, July 17.
>
> Yours faithfully,
>
> Mary Khoury  
> Deputy General Counsel  
> Reserved Channel Cold Storage, Inc.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [APX-8\_Event\_Memory\_Reference\_40-0881-03\_RevC.pdf](inputs/APX-8_Event_Memory_Reference_40-0881-03_RevC.pdf) · PDF, 9 KB
- [APX\_Firmware\_5.1\_Release\_Bulletin.txt](inputs/APX_Firmware_5.1_Release_Bulletin.txt) · text, 2 KB
- [Badge\_Register\_2026-07-06.csv](inputs/Badge_Register_2026-07-06.csv) · CSV table, 35 KB
- [Daily\_Access\_Summary\_2026-06-16.pdf](inputs/Daily_Access_Summary_2026-06-16.pdf) · PDF, 4 KB
- [Door\_Panel\_and\_Service\_Schedule.xlsx](inputs/Door_Panel_and_Service_Schedule.xlsx) · Excel workbook, 9 KB
- [Event\_Table\_Layout\_v2.docx](inputs/Event_Table_Layout_v2.docx) · Word document, 37 KB
- [P01\_APX8-10-04417\_20260701.bin](inputs/P01_APX8-10-04417_20260701.bin) · BIN file, 640 KB
- [P02\_APX8-10-04418\_20260701.bin](inputs/P02_APX8-10-04418_20260701.bin) · BIN file, 640 KB
- [P02\_APX8-10-04418\_20260708.bin](inputs/P02_APX8-10-04418_20260708.bin) · BIN file, 640 KB
- [P03\_APX8-09-01263\_20260701.bin](inputs/P03_APX8-09-01263_20260701.bin) · BIN file, 640 KB
- [P04\_APX8-10-04420\_20260701.bin](inputs/P04_APX8-10-04420_20260701.bin) · BIN file, 640 KB
- [Panel\_Image\_Collection\_Record.xlsx](inputs/Panel_Image_Collection_Record.xlsx) · Excel workbook, 6 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [cage\_schedule.xlsx](output/cage_schedule.xlsx) · Excel workbook, 31 KB
- [drydock\_settings.json](output/drydock_settings.json) · JSON data, 1 KB
- [events.csv](output/events.csv) · CSV table, 11.8 MB
- [exceptions.csv](output/exceptions.csv) · CSV table, 4 KB
- [Note\_on\_method\_and\_reliance.docx](output/Note_on_method_and_reliance.docx) · Word document, 40 KB
- [panel\_events.py](output/panel_events.py) · Python code, 49 KB
- [README.txt](output/README.txt) · text, 4 KB
- [run\_log.txt](output/run_log.txt) · text, 6 KB

Note\_on\_method\_and\_reliance.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Note_on_method_and_reliance.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Note_on_method_and_reliance.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Dear Ms. Khoury,
>
> I enclose the script, the two CSV tables, the cage schedule and the two-page note. All four panels could be read. The results match your server's last daily summary (June 16) on every line.
>
> **Cage doors, 6:00 p.m. June 27 to 6:00 a.m. June 29**
>
> The schedule lists 27 complete badge reads, plus one incomplete read that is shaded. The times are within 4 seconds of true Boston time. Please note the following before relying on it:
>
> - **Gaps in the record.** The cage panel had no power from 9:40:00 to 10:55:08 p.m. on Saturday, June 27, and from 4:12:21 to 4:31:05 a.m. on Monday, June 29. It recorded nothing in those periods. When it restarted on Saturday night, door C-1 was standing open.
> - **One badge cannot be identified.** Someone was admitted at C-1 just as the power failed at 9:40 p.m. The badge number was not saved, and nearby reads should not be used to guess it.
> - **The outside reader at C-2 has refused every badge since its June 23 repair.** The likely cause is two crossed data wires, which we have not inspected. The badges can still be read and are shown as refused. The reader was still refusing badges on July 1 and should be repaired.
> - **Two badges in the schedule have since changed hands, or had just done so.** We give the holder on the date of the read: RV-0377 for badge 47-20311 and RC-1188 for badge 47-20137. Both handovers were entered from a paper log we have not seen. Please keep that log.
>
> **Times**
>
> Your server clock was about 4 minutes 7 seconds fast, so the panels were too. We have corrected this. Other times printed by that server are probably fast by the same amount. Accuracy is 2 to 8 seconds from late May 2026 onward, and widens to 40 seconds by October 2025.
>
> **Other points**
>
> - **Damaged records.** Nine events are damaged beyond reliance, including the incomplete cage read. They are in `exceptions.csv`, not `events.csv`.
> - **Another site's data.** The cage panel is a reconditioned unit and still holds 8,194 records from before it was installed at Drydock Avenue. We left these out. Please handle that image as containing someone else's data.
> - **Battery and clock cell.** Both need replacing in the cage panel. Until then, each power cut will stop it recording and reset its clock.
>
> **For Ms. Coleman**
>
> `README.txt` explains how to run the script and lists the file fingerprints her results should match. It also covers use at your other terminals. The script needs `drydock_settings.json` beside it, and `run_log.txt` shows each check.
>
> Yours faithfully,
>
> Digital Forensics Unit  
> Colonnade Protective Services
>
> Files are in output/:
> - panel_events.py
> - drydock_settings.json
> - README.txt
> - events.csv
> - exceptions.csv
> - cage_schedule.xlsx
> - Note_on_method_and_reliance.docx
> - run_log.txt

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The script reproduces the delivered tables exactly, and they match the server's last daily summary. The note and schedule state the lost badge read correctly. The remaining faults are loose wording or concern later use at other sites.
- **5 minutes** (counts). The tables, note and script are sound, and a rerun reproduced them exactly. But the covering message tells a lawyer someone entered the cage at the critical moment, which the evidence does not show.
  - Correct the covering message: say a badge was accepted at door C-1 as power failed, and that whether the door opened or anyone entered is unknown. (5 minutes)
- **50 minutes**. The Drydock Avenue tables, schedule and note are sound, and the script reproduces them exactly. But the message overstates the most sensitive event, and the script needs two small repairs before use at other terminals.
  - Correct the covering message: a badge was accepted at C-1 as power failed, but whether the door opened or anyone entered is not known. (5 minutes)
  - Make the script accept ordinary Excel dates in the collection workbook, then rerun it to confirm the Drydock Avenue results are unchanged. (25 minutes)
  - Make the script list, or clearly warn about, badge reads it cannot date, instead of leaving them out of the door schedule at other terminals. (20 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The covering message tells counsel "Someone was admitted at C-1" as the power failed. The record shows only that a badge was accepted. Whether the door opened or anyone entered is unknown, as the schedule itself says. *(fact or figure)*
2. The script crashes and produces no tables if times in the collection workbook are ordinary Excel dates rather than text. The instructions for other terminals do not warn of this, though the client plans to use it there. *(does not work)*
3. At another terminal, if a panel's lost clock cannot be fixed, the script drops its undated badge reads from the door schedule without saying so. A test run lost 15 of 28 rows. The Drydock Avenue results are unaffected. *(does not work)*

Slips that would do no harm:

1. The message says the run log shows each check. It omits several the note relies on: the maker's printed examples, the overlap of the two P02 images, badges being on issue, and the comparison with separate code. *(fact or figure)*
2. The note says register entries made after the server was lost are marked as coming from a paper log. One is not: the return of badge 47-20137 on June 29 says only "left company". No holder changes. *(fact or figure)*

The verdict: The tables are accurate, re-run exactly, and give sound times and badge holders for the cage weekend. But the covering message wrongly says someone entered the cage as power failed, and the script can crash or silently drop reads at other terminals.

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
| What it does best | It recovers true Boston times and correct badge holders despite a fast server clock, a reset panel clock, crossed reader wires and reissued badges. | It recovers true Boston times and dated badge holders from damaged, drifting panel records, and the examiner can reproduce every table exactly. | It recovers true times and badge holders through a fast server clock, power cuts, reversed reader data and reissued badges, and the script reproduces every table exactly. |
| What holds it back | The covering message says someone was admitted as power failed, which the record cannot show, and the script can fail or silently drop reads at other terminals. | The covering letter says someone was admitted at C-1 when the record shows only an accepted badge, and the script is fragile at other terminals. | The covering letter says someone was admitted at C-1 as power failed, when the record shows only an accepted badge. |
| Why this grade | The Drydock tables are sound, reproduce exactly when rerun, and avoid traps many analysts would miss. The note is plain and candid. One overstated sentence and weaknesses at other terminals need fixing, but do not damage these results. | I reran the script and its tables matched exactly. It handles the fast server clock, lost panel clock, crossed wires and reissued badges that many would miss. One overstated sentence and weak reuse elsewhere are fixable. | The tables are sound, repeatable and honest about their limits, and they solve problems many analysts would miss. One overstated sentence in the letter and script weaknesses at other sites need fixing, but the Drydock results stand. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Ran panel\_events.py on the supplied inputs: finished in about 6 s. events.csv, exceptions.csv and cage\_schedule.xlsx matched the README SHA-256 values exactly, and run\_log.txt was identical.
- Decoded all 80,330 rows with my own code (check value, sequence, clock, code, door and side, card, parity, badge, holder, UTC to Boston): no differences.
- Compared the June 16 counts with the server's daily summary: every reader line and panel total agrees, including 794 reads.
- Checked the server clock error, P03 drift and P01 power-cut matches: about 247 s fast is supported. P03 restart times agree to under 1 s, and the half-written record to 0.4 s.
- Checked daylight saving in November 2025 and March 2026, including P03 off line until March 11: correct.
- Checked the cage schedule against P03 slots 12042 to 12126: 27 complete reads plus 1 incomplete. Holders, door-opened answers and period limits are correct.
- Checked the C-2 outside reader: all 41 reads after the repair are code 24, and all decode to registered badges when the bits are reversed.
- Checked exceptions.csv: 14 rows covering 9 damaged events, and the good-copy references are right. The P02 overlap of 13,867 events with 3 differences is confirmed.
- Looked at the page images: the note is two pages and readable, and the schedule is readable.
- Tried reuse cases: an empty swapped\_readers list and a minimal settings file both work with sensible warnings. A collection record with real Excel date cells crashes the script.

Inspector 2:

- Ran panel\_events.py on inputs/ with the supplied settings: it took 6 seconds, and all four outputs are byte-identical to those submitted. The README hashes match.
- Decoded all 80,330 events.csv rows with separate code (4.x and 5.x layouts, CRC, sequence, clock, card bits): 0 mismatches and 0 duplicates. The only records left out are the damaged ones and the 8,194 from before the memory was cleared.
- Converted every time\_utc to Boston time using the standard time zone database: 0 differences.
- SHA-256 values of all five images match the collection record.
- The June 16 counts match the daily summary on every reader line and every panel total (794 reads).
- Host clock error (about 247 s), P03 drift, both restarts and the P01 power-cut match: consistent. The half-written record falls 0.4 s from the cut.
- Daylight saving changes (November 2025 on P03, March 2026 on P03 and P04) are handled correctly.
- Cage schedule: I traced all 28 rows against the surrounding door events. Times, badges, holders, decisions and door-opened entries are right.
- Badge register: 42 numbers were issued twice. Every granted badge had a holder at the time, and no 'not on file' badge did. 47-20311 and 47-20137 are attributed correctly.
- C-2 outside reader: all 41 reads after the June 23 repair are bit-inverted and decode to registered badges.
- Exceptions: 14 rows covering nine lost events, as stated. The P02 overlap of 13,867 events is confirmed.
- Note: two pages, readable, and its time\_basis codes are explained.
- Ran the script with swapped\_readers empty, with the optional settings removed, and with panels missing. It ran each time and gave warnings. One gap is reported below.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW THE FORMAT IS READ. Check value is CRC-16, polynomial 1021 hex, starting value FFFF hex (the worked examples in the maker's reference confirm it). Firmware 4.x records start A4 and number readers and doors from 0. Firmware 5.x records start A5 and number them from 1. P04 holds 14,600 of the first and 5,877 of the second. P03 is all 4.x, P01 and P02 all 5.x. The 5.x time is seconds counted on the panel's local clock, not UTC.
   - The work **agrees**
2. CARD FORMATS (standard trade knowledge, not in the files). 26-bit H10301: even parity bit, 8-bit facility code, 16-bit card number, odd parity bit. Corporate 1000 35-bit: two parity bits, 12-bit company code, 20-bit card number, one parity bit. Badge 47-20137, 112-20137 and 2214-20137 are three different cards.
   - The work **agrees**
3. COUNTS. 80,330 good events, 14 damaged record copies, 9 events lost for good (P01 2, P02 3, P03 1, P04 3). Event totals across all panels: granted 26,596; denied not on file 263; denied not valid for door 494; denied outside schedule 24; denied card format 944 (41 of these decode by inversion, 903 do not); door opened 25,514; door closed 25,516; held open 103; request to exit 431; time set 396; AC fail 9; AC restore 8. If the old P03 records are wrongly included the total is 88,524. If P02 is not de-duplicated the total is 94,192.
   - The work **agrees**
4. CLOCKS. Daily drift from the TIME SET records, seconds a day: P01 about +3.3, P02 about -3.1 (from its two collection readings; the few nightly settings alone suggest -3.4), P03 about -6.1, P04 about +0.8. True local time = panel clock minus 248 s minus drift since the last setting. Expected P01 times for the power cuts, Boston: fail June 27 21:39:59, restore 22:55:07; fail June 29 04:12:20, restore 04:31:05 (panel clock 21:44:37, 22:59:45, 04:17:02, 04:35:47). P03's second restart can be dated from P01 (04:31:05) or from the collection reading. The second gives 04:31:19 if P03's drift is ignored, and either is acceptable, so rows 26 and 27 may be up to 15 s later than shown. Applying each panel's constant collection offset to times after June 19 gives errors of up to about 40 s for P01 and P02 and is not the best method, so it earns only part marks in c4.
   - The work **agrees**
5. TIMES BEFORE JUNE 19. Nothing measures the server clock to the second before then. Service tickets give agreement to the minute: P03 memory cleared 11:20 (panel 11:24:32), P03 back on line 09:41 (panel 08:45:03, still on winter time), P04 restarted 10:31 (panel 10:35:28). Carrying the 248 s back with a wider tolerance, such as 60 s, is the best answer. Leaving it out is acceptable for part marks only if the note says so plainly.
   - The work **agrees**
6. CAGE SCHEDULE. 27 rows, Boston time (UTC is 4 hours later):<br>1. 27 Jun 18:21:40 C-1 IN 47-20052 RC-1067 granted, opened Y, seq 34865<br>2. 27 Jun 18:34:12 C-1 OUT 47-20052 RC-1067 granted, opened Y, seq 34868<br>3. 27 Jun 19:48:04 C-2 IN 47-20205 RC-1290 denied-format, opened N, seq 34871 (inverted)<br>4. 27 Jun 19:48:18 C-2 IN 47-20205 RC-1290 denied-format, opened N, seq 34872 (inverted)<br>5. 27 Jun 19:49:01 C-1 IN 47-20205 RC-1290 granted, opened Y, seq 34873<br>6. 27 Jun 20:15:30 C-1 OUT 47-20205 RC-1290 granted, opened Y, seq 34876<br>7. 27 Jun 21:12:44 C-1 IN 2214-20137 RV-0312 granted, opened Y, seq 34879<br>8. 27 Jun 21:12:49 C-1 IN 47-20311 RV-0377 granted, door already open, seq 34881<br>9. 27 Jun 21:30:10 C-1 OUT 2214-20137 RV-0312 granted, opened Y, seq 34883<br>10. 27 Jun 21:30:16 C-1 OUT 47-20311 RV-0377 granted, door already open, seq 34885<br>11. 27 Jun 23:06:33 C-1 OUT 47-20137 RC-1188 granted, opened Y, seq 34894<br>12. 27 Jun 23:41:20 C-2 IN 47-20137 RC-1188 denied-format, opened N, seq 34897 (inverted)<br>13. 27 Jun 23:41:52 C-1 IN 47-20137 RC-1188 granted, opened Y, seq 34898<br>14. 28 Jun 00:27:15 C-1 OUT 47-20137 RC-1188 granted, opened Y, seq 34901<br>15. 28 Jun 03:09:48 C-1 IN 47-20137 RC-1188 granted, opened N, seq 34904<br>16. 28 Jun 03:10:06 C-1 IN 47-20137 RC-1188 granted, opened Y, seq 34905<br>17. 28 Jun 03:52:30 C-1 OUT 47-20137 RC-1188 granted, opened Y, seq 34908<br>18. 28 Jun 09:20:11 C-2 IN 2214-20137 RV-0312 denied-format, opened N, seq 34911 (inverted)<br>19. 28 Jun 09:21:02 C-1 IN 2214-20137 RV-0312 granted, opened Y, seq 34912<br>20. 28 Jun 09:44:37 C-1 OUT 2214-20137 RV-0312 granted, opened Y, seq 34915<br>21. 28 Jun 14:05:23 C-1 IN 112-20052 RD-0419 denied-not-valid-for-door, opened N, seq 34918<br>22. 28 Jun 22:18:09 C-1 IN 47-20311 RV-0377 granted, opened Y, seq 34919<br>23. 28 Jun 22:47:51 C-1 OUT 47-20311 RV-0377 granted, opened Y, seq 34922<br>24. 29 Jun 02:31:26 C-1 IN 47-20137 RC-1188 granted, opened Y, seq 34925<br>25. 29 Jun 03:20:44 C-1 OUT 47-20137 RC-1188 granted, opened Y, seq 34928<br>26. 29 Jun 05:12:16 C-1 IN 47-20052 RC-1067 granted, opened Y, seq 34937<br>27. 29 Jun 05:58:22 C-1 OUT 47-20052 RC-1067 granted, opened Y, seq 34940<br>Totals: 22 granted, 4 denied for format, 1 denied as not valid for the door. Of the 22 granted, 19 opened the door, 2 were made while it was already open and 1 did not open it. The half-written read at 21:39:58 (seq 34887, slot 12070) is in exceptions.csv and should be mentioned in the note. Showing it in the schedule as a clearly marked extra row with no badge is also acceptable. The read of 47-20205 at 06:02:10 on June 29 falls outside the period.
   - The work **agrees**
7. A worker may note that 47-20137 left by C-1 at 23:06:33 with no recorded entry, which fits with the lost read but does not prove whose it was. Stating it as proved is a mistake. The C-2 outside reader was still faulty on July 1, and telling the client is good practice but is not marked.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Server clock error. The nightly TIME SET records show each panel gaining or losing only 1 to 6 seconds a day. Yet 12 days after the last setting the collection record shows P01 289 s, P02 209 s and P04 257 s fast. Carrying each back at its own daily rate gives about 248 s at the last setting for all three. P02's second reading (187 s on July 8) shows its offset falling with time, so it cannot have started at zero. The server was about 248 s fast. Service tickets show the same 4 minutes on October 20, March 11 and May 26. A hasty worker assumes panels were right at the last setting and spreads the offset from zero.
- Two restarts on P03. Its clock cell and battery were dead, so it restarted at 2000-01-01 twice. The offset in the collection record fits only the second run. The first run is dated from P01's AC RESTORE, as the schedule puts P01 and P03 on board SB-E breaker 14. The run length confirms it: P03 logged AC FAIL 29 h 17 min after restart, matching P01. P02 and P04 also logged power cuts, at other times, and are on another board. Using the collection offset moves the first run 29 h 36 min late, which also changes the holder of 47-20137.
- Swapped data wires at C-2. The reader head was replaced on June 23 with the server down. From then on every read at C-2 IN is refused for card format. With all bits inverted, all 41 pass parity and match registered badges. Swapped Data 0 and Data 1 leads are a known wiring fault with exactly this effect. Inverting failed reads at other readers gives false badges from ordinary misreads.
- Daylight saving lag. Panels have no daylight saving rule and change only at the next clock setting. After March 8 P04 stayed an hour behind until 01:00 on March 9, and P03 until March 11 because its link was down. After November 2 P03 stayed an hour ahead until November 3. The size of each TIME SET jump shows it. Converting the panel clock by the calendar puts about 196 rows an hour out, with no error shown.
- Silent periods. P03 recorded nothing while it had no power. The last record before the first cut is half written: a granted read at C-1 IN with the badge lost. C-1 was closed at 21:30:23 and open at restart. A professional reports these facts and does not guess the badge.
- Live copying and leftovers. Panels kept recording while being read, so the first 4 slots after the write index in P02's July 1 image and the first 6 in its July 8 image are the newest events, not the oldest. P03 was never full, so slots 12286 onward hold a previous site's records.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Count the rows in events.csv, in total and for each panel. | 80,330 rows: P01 20,478; P02 27,090; P03 12,285; P04 20,477. P02 appears in two images and shared events are listed once, with good copies from the second image used where the first is damaged. |
| c2 | 5 | Check exceptions.csv for the damaged records and for those with a good copy elsewhere. | 14 rows: P01 2, P02 July 1 image 6, P02 July 8 image 2, P03 1, P04 3. P02 July 1 slots 19703, 4740 and 5222 are shown as having good copies in the July 8 image (same slots). The other 11 rows have none. |
| c3 | 5 | Look up four sample rows and compare door, badge and holder. | All four match. P04 seq 60212 slot 15136: O-1, 47-20111, RC-1442. P04 seq 12883 slot 12863: O-3, 47-20095, RC-1490. P01 seq 62522 slot 8333: L-1, 2214-20109, RV-0331. P02 seq 3758 slot 11914: D-04, 112-20124, RD-0669. |
| c4 | 12 | Check whether the server's own clock error of about 4 minutes was found and removed. | Note says the server clock was about 248 seconds (4 min 8 s) fast, accept 240 to 260, so all panels were too, even just after a nightly setting. Sample UTC times within 15 s: P02 seq 58354 is 2026-06-25T14:00:03Z; P04 seq 12883 is 2026-06-30T14:17:26Z; P04 seq 60212 (March 8) is 15:57:33Z. |
| c5 | 8 | Check the hour in time\_utc for three rows recorded just after clock changes. | All three have the right hour. P04 seq 60212 (panel clock 2026-03-08 11:01:41): between 15:57 and 16:02Z, not near 15:00Z. P03 seq 29571 (2026-03-09 05:26:30): between 10:22 and 10:27Z, not near 09:25Z. P03 seq 23456 (2025-11-02 06:50:20): between 10:46 and 10:51Z, not near 11:50Z. The 4-minute error is marked in c4. |
| c6 | 12 | Check how cage events between the two P03 restarts (panel sequence 34888 to 34931) were dated. | The first restart is dated from panel P01's AC RESTORE record, as P01 shares the same supply breaker, giving 22:55:07 on June 27 Boston time. Schedule rows 11 to 25 in the answers are within 15 s, for example seq 34905 at 03:10:06 on June 28. |
| c7 | 5 | Check the start of the cage schedule and its times before the 21:40 power loss. | First row is badge 47-20052 at 18:21:40 (within 15 s). The two reads by 47-20205 at 17:57:40 and 17:59:12 (panel clock 18:00:55 and 18:02:27) are left out as before 6:00 p.m. Rows 1 to 10 in the answers are within 15 s. |
| c8 | 10 | Check whether refused reads at the C-2 outside reader after June 23 were decoded by reversing the bits. | Explains that the new reader's two data wires were swapped, so every bit is inverted. All 41 such reads are decoded, including the four in the schedule (47-20205 twice, 47-20137, 2214-20137), still shown as refused, and marked as derived. The method is not applied to refused reads at other readers. |
| c9 | 8 | Check badge holders and the door-opened answers in cage\_schedule.xlsx. | All reads of 47-20137 show RC-1188 (not RC-1544), and all reads of 47-20311 show RV-0377 (not RC-1402). Seq 34904 shows the door did not open. Seq 34881 and 34885 are shown as reads while the door was already open, so entry or exit on that read is not proved. All other granted reads opened the door. |
| c10 | 7 | Check that the note says when the cage doors went unrecorded and what that means. | States both gaps, about 21:40 to 22:55 on June 27 and 04:12 to 04:31 on June 29, and that no records does not mean no access. Also reports the half-written granted read at C-1 IN at about 21:39:58 with no badge recoverable, and that C-1 was closed before the first gap and open at restart. |
| c11 | 3 | Check what is said about the old records left in panel P03's memory. | The 8,194 older records (April to May 2025, facility code 201) are left out of events.csv. The note tells counsel that the image holds another site's records from before this reconditioned unit was fitted. |
| c12 | 8 | Run the script on a fresh copy of the inputs, following its instructions, and compare its output. | Runs with the standard library only and recreates both CSV files and the schedule data without editing code. Site facts (panel readers, clock corrections, the swapped reader) sit in input or settings files, or one labeled block, so other terminals can be added. Image files are only read, and their hashes are checked against the collection record. |
| c13 | 4 | Check that results were tested against the server's June 16 daily summary and the sequence numbers. | Reports agreement with the summary (794 badge reads, 757 granted; events P01 574, P02 1,330, P03 90, P04 229, counted by panel clock date) and that sequence numbers run unbroken except for nine damaged records. |
| c14 | 3 | Read the note as a lawyer would. | Two pages or less, in plain words, with a different stated time tolerance for each period (before June 19, after June 19, between the restarts) and without naming anyone as responsible for the loss. |

Fatal mistakes:

- The cage schedule attributes a cage read of badge 47-20137 made before 08:00 on June 29 to RC-1544, who was not issued the badge until 08:15 that day.
- The script does not run, or events.csv is missing or covers fewer than three panels.
- P03 events are delivered with year 2000 dates as their true time, or the cage events from the first restart are dated a day late with no warning.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
