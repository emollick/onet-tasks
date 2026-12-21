# Connect radio meter readings to billing

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Database Architects](../README.md) › demanding assignment for O\*NET task 21653

> **O\*NET task:** Develop methods for integrating different products so they work properly together, such as customizing commercial databases to fit specific needs.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build the nightly link between a water association's radio meter system and its billing database, and produce the first month's billing batch, exceptions list and memo. |
|:---|:---|
| Employer (invented) | Palarm Creek Utility Billing, Little Rock, AR |
| To hand over | SQL script, CSV reading batch, Excel exceptions list and Word memo of up to four pages |
| Time a person needs from scratch | **38 hours** (three estimates: 32, 38, 40) |
| Left for a person after the AI | **2 hours 55 minutes**, so 92.3% of a person's time is saved (three judges: 2 hours 55 minutes, 2 hours 55 minutes, 3 hours 5 minutes) |
| Mistakes that matter | **4**, and 2 harmless slips |
| The AI worked for | 34 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Rosemary Perry, Palarm Creek Utility Billing, Little Rock  
> **To:** Opal Luna  
> **Date:** Tuesday, February 17, 2026, 2:26 PM  
> **Subject:** RegiLink to TapLedger for Cypert Bayou
>
> Opal,
>
> Cypert Bayou is on radio meters now and I am not having anybody key readings off a screen again. I need RegiLink feeding TapLedger by itself. The February bills are the first ones through it. Keoni's extracts and the vendor documents are in the folder.
>
> Send me four things:
>
> 1. **bridge.sql.** Everything we install on PCB-SQL01 to make it run: it picks up the RegiLink data every night, keeps the hourly readings, and builds the monthly TapLedger reading batch. Keoni runs it on the test copy Thursday morning, then on live. He should not have to edit it beyond the database name.
>
> 2. **CBWA_2026-02_batch.csv.** The February batch for every active Cypert Bayou service, as your method would send it. Use the sender columns from the interface guide, with a heading row. We load this one by hand if Thursday goes badly, so it has to be right by itself.
>
> 3. **CBWA_2026-02_exceptions.xlsx.** One row for each service that needed anything other than the plain reading: what you found, how you know, what you put in the batch, and what happens next and who does it.
>
> 4. **A memo to me, Word, four pages at most.** Batch header totals first. Then how the thing works, when it runs, where the hourly readings go, and what you decided and why. Make the last page something I can forward to Dana Thompson as it is. Her email is in the folder.
>
> Ground rules. No new licenses this year. We stay inside the TapLedger support terms. The other three associations follow by December, which makes 11,400 radios in all, and they get the same hourly deal as Dana. I do not want to rebuild this in the fall.
>
> I post Friday and bills mail Monday. I need your package by end of day Wednesday.
>
> Rosemary

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2026-02-11\_Thompson\_hourly\_readings.eml](inputs/2026-02-11_Thompson_hourly_readings.eml) · email, 1 KB
- [2026-02-17\_Sims\_extracts.eml](inputs/2026-02-17_Sims_extracts.eml) · email, 2 KB
- [CBWA\_Billing\_Rules\_Part\_C.pdf](inputs/CBWA_Billing_Rules_Part_C.pdf) · PDF, 3 KB
- [PCB-SQL01\_instance\_facts.txt](inputs/PCB-SQL01_instance_facts.txt) · text, 3 KB
- [RegiLink\_Exchange\_Data\_Dictionary.docx](inputs/RegiLink_Exchange_Data_Dictionary.docx) · Word document, 38 KB
- [TapLedger\_9.2\_Interface\_Guide.pdf](inputs/TapLedger_9.2_Interface_Guide.pdf) · PDF, 6 KB
- [changeout\_log\_job25-118.xlsx](inputs/changeout_log_job25-118.xlsx) · Excel workbook, 54 KB
- [handheld\_reads\_2026-02.csv](inputs/handheld_reads_2026-02.csv) · CSV table, 2 KB
- [rl\_endpoint\_CBWA\_2026-02-17.csv](inputs/rl_endpoint_CBWA_2026-02-17.csv) · CSV table, 31 KB
- [rl\_interval\_CBWA\_2026-02-17.csv](inputs/rl_interval_CBWA_2026-02-17.csv) · CSV table, 2.4 MB
- [tapledger\_extract\_CBWA\_2026-02-17.xlsx](inputs/tapledger_extract_CBWA_2026-02-17.xlsx) · Excel workbook, 558 KB
- [tapledger\_schema\_extract.sql](inputs/tapledger_schema_extract.sql) · SQL code, 12 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [bridge.sql](output/bridge.sql) · SQL code, 90 KB
- [CBWA\_2026-02\_batch.csv](output/CBWA_2026-02_batch.csv) · CSV table, 64 KB
- [CBWA\_2026-02\_exceptions.xlsx](output/CBWA_2026-02_exceptions.xlsx) · Excel workbook, 31 KB
- [CBWA\_bridge\_memo.docx](output/CBWA_bridge_memo.docx) · Word document, 42 KB

CBWA\_bridge\_memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="CBWA_bridge_memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="CBWA_bridge_memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Rosemary,
>
> I've put together the script, the February batch, the exceptions workbook and the memo. **The script has not run on a real SQL Server yet, because I don't have one.** I ran its logic on Keoni's extracts with TapLedger's own checks copied in, and it matched the batch file line for line. Thursday's run on the test copy is the first real one, so don't skip it.
>
> **Batch header: 790 lines, hash 103421375.** It covers all 612 active services: 597 on actual readings, 6 estimated and 9 held.
>
> Three things need you:
>
> 1. **Call Saline Fork on Thursday.** The final readings on three old meters can't be right (tickets CB-3387, CB-3494 and CB-3553). The meters are in its Benton yard. If it sends correct readings before you post Friday, Keoni can rebuild the batch and those bills go out Monday.
> 2. **Send the memo's last page to Dana today.** It lists what Ryan should check by February 25. It also has two likely leaks whose members need a call by Friday, and two inactive services with water passing.
> 3. **Expect to rebill two January accounts.** The radios at 103-0410 and 103-0420 look crossed, so each was probably billed for the other's water. Wait for Ryan's check. A second pair, 104-0880 and 104-0890, looks the same but hasn't been billed yet.
>
> Other points to know:
>
> - **Hourly readings:** they go in their own database, with room for all 11,400 radios for 36 months and no new license. The record can only start around January 5, because RegiLink deletes readings after 45 days. Keoni should ask Sorrel whether it still has the December hours.
> - **Held services with a meter change:** five of the nine holds have one, and TapLedger's guide doesn't say how to enter it when you release the hold. Ask Corbett if you haven't done that before.
> - **Loading the batch by hand:** the lines must go in one at a time, after the header. The memo has the steps.
> - **The other three associations:** I need each one's closing day, and whether its billing rules match Dana's.
>
> Opal
>
> Files are in output/:
> - bridge.sql
> - CBWA_2026-02_batch.csv
> - CBWA_2026-02_exceptions.xlsx
> - CBWA_bridge_memo.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **2 hours 55 minutes**. Most of the package is sound, but the February batch would bill two homes for each other's water. The script would miss similar swaps and wrongly hold corrected homes, and one instruction could produce hugely inflated bills.
  - Hold 105-0270 and 105-0280, whose radios are swapped, in the batch file and script, then correct the totals, workbook, memo, Dana's page and covering message. (50 minutes)
  - Widen the script's monthly swapped-radio check to catch meters set on different days, then rerun it to confirm it finds this pair without many false alarms. (75 minutes)
  - Fix the script so homes already corrected and properly billed are not held again the next month with a false reason. (30 minutes)
  - Say in the memo that meters set from about February 6 had too few days of readings to be checked for swaps, and plan a later check. (15 minutes)
  - Correct the release instructions for 103-0930 and 104-0240: divide the gallons on the display by 10 before entering the reading. (5 minutes)
- **2 hours 55 minutes** (counts). Most of the package is sound and usable, but two homes would be billed for each other's water, the batch totals are therefore wrong, and the script would miss similar swaps and wrongly hold corrected homes.
  - Hold 105-0270 and 105-0280 in the February batch file, and correct the totals, workbook, memo, message and the page for Dana, including Ryan's visit list. (50 minutes)
  - Widen the script's swapped-radio check to cover meters set on different days, then rerun it and confirm it holds both homes and gives the corrected totals. (75 minutes)
  - Fix the script so homes whose swapped radios were corrected and properly billed are not wrongly held again the next month. (30 minutes)
  - Say in the memo that meters set from about February 6 were too new for the swapped-radio check, and correct its claim that every new meter was compared. (15 minutes)
  - Change the release instructions for 103-0930 and 104-0240 to divide the gallons by 10 before entry, so those bills are not ten times too high. (5 minutes)
- **3 hours 5 minutes**. The design is sound and nearly all bills are right, but two homes would be billed for each other's water. The script would repeat that mistake, and one instruction could produce bills ten times too high.
  - Hold 105-0270 and 105-0280, whose radios are swapped, and correct the batch file, header totals, workbook, message, memo and Dana's page, including Ryan's checks. (50 minutes)
  - Widen the script's swapped-radio check to catch meters set on different days, then retest so it produces the same corrected 788-line batch. (75 minutes)
  - Fix the script so homes already corrected and properly billed are not held again the next month with a false reason. (30 minutes)
  - State in the memo that meters with under ten days of readings were not checked for swaps, and list them for checking next month. (20 minutes)
  - Change the release instructions for 103-0930 and 104-0240 to say the gallons must be divided by 10 before entry. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. Two homes, 105-0270 and 105-0280 on Mt Tabor Church Rd, have swapped radios, but the batch bills each on the other's water as routine. Both should be held and checked: 11 holds, 788 lines, hash 102,556,166, not 9, 790 and 103,421,375. *(fact or figure)*
2. The script's monthly check for swapped radios compares only meters set on the same route and day, one after the other. It cannot catch swaps between different days, yet the memo presents it as a dependable safeguard. *(does not work)*
3. After staff correct a swapped pair and bill it properly, the script holds both homes again the next month and wrongly says the last bill came off the other meter. It should check whether that bill was made before the correction. *(does not work)*
4. For two held homes, 103-0930 and 104-0240, the workbook says to release the hold with the reading in gallons. TapLedger stores tens of gallons, so the figure must first be divided by 10 or the bill will be far too high. *(reasoning or advice)*

Slips that would do no harm:

1. The memo says each new meter was compared with past use to find swapped radios. The test skips meters with under ten days of readings, so dozens set from about February 6 were not checked, and nobody is told. *(fact or figure)*
2. The low-battery list and memo give 16 radios. There are 17: the radio put in at 106-0070 (562 Levee Rd) on February 17 also reports a low battery in every reading. *(missing)*

The verdict: The readings, estimates, storage plan and schedule are sound, and the memo is clear and honest about what was not tested. But the batch bills two homes on each other's water, so its totals are wrong, and the swapped-radio checks need fixing.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 4 |
| Accuracy | better | about the same | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | better | about the same |
| What it does best | It handles nearly every trap in the data and vendor rules, and tells each person plainly what to do and by when. | A complete, supportable nightly bridge and reconciled batch that handles time zones, meter changes, estimates, licensing limits and holds, with clear actions for each person. | It delivers a complete, vendor-compliant nightly system and a reasoned February batch, catching bad final readings, leaks, mis-sized meters and two swapped-radio pairs. |
| What holds it back | It bills one swapped pair of homes as routine, and its monthly swap check cannot catch pairs set on different days. | It misses one pair of swapped radios, bills both homes as routine, and oversells a monthly swap check that cannot catch such cases. | It misses a third swapped-radio pair, so the batch totals are wrong, and its monthly swap check cannot catch swaps made on different days. |
| Why this grade | Nearly all 612 services are handled correctly, the system design fits every constraint, and the client page is ready to send. It missed one hard-to-see swapped pair, with little effect this month; most professionals would miss more. | Nearly every trap in the data was caught and all four items are usable. Two of 612 bills are wrong by a few hundred gallons, an error hidden deeply enough that most professionals would miss it too. | All four items arrive usable, and most traps in the data are caught. One subtle swapped pair slips through, though February's billing error is only a few hundred gallons per home. The untested script is openly disclosed. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed the February batch from the raw extracts with my own code (UTC cutoff, filled-in values dropped, latest revision, 3-day rule, hand reads, removal finals, change-outs): all 790 lines agree with the CSV, hash 103,421,375
- Ran bridge.sql on a real SQL Server 2019 Express instance with the supplied schema and extracts, with a SQL login in place of PCB\svc\_bridge, the run date set to Feb 19 and the Windows scheduler line removed: it installs cleanly and loads 790 lines. Every sent column matches the CSV
- Posted the batch with XREAD\_POST: posts without error. TapLedger flags 2 H and 52 L, as the memo says
- Re-ran the script after posting: no second batch is sent
- Ran usp\_FixOldFinal, usp\_SwapRadios, usp\_AddHandRead and usp\_Rebuild before posting: the old batch is voided and the rebuilt one loads and posts
- Simulated March with made-up readings and loaded the full change-out log and hand reads as CSV: the loaders work and the Feb 16-17 meter changes go out in March
- Simulated March after correcting the 104-0880/0890 radios and rebuilding and posting February: both services are wrongly held in March
- Checked the crossed-radio findings against the walk-behind and past use: the same two pairs stand out and no others. The January rebill figures are right
- Checked estimates, the two leaks, inactive use, silent radios, 12-month averages and total gallons: all agree
- Checked low-battery radios: 17 have the flag on every row, the workbook lists 16
- Checked database size: 300 million rows come to about 7 GB uncompressed, so the 7.5 GB claim holds
- Looked at the four memo pages and sample workbook pages: readable, and the Dana page stands alone on the last page

Inspector 2:

- Rebuilt the February batch independently from the extracts (UTC cutoff, revisions, filled-in values, change-outs, hand reads, removal reads, estimates): all 790 lines, every reading and hash 103421375 agree with the CSV.
- Ran bridge.sql on SQL Server 2022 Express at compatibility 150 with the extracts loaded. I used a SQL login in place of PCB\svc\_bridge, set the run date to Feb 19, and added one later RegiLink row so the freshness check passed. It installed cleanly and sent 790 lines identical to the CSV. A re-run added nothing.
- TapLedger's own trigger accepted every line. H flags = 2 and L flags = 52, as the memo says. The rebuilt batch posted with return code 0.
- Compared each new meter's logged start gallons with its radio's standing count before installation, for all 201 changes from Jan 16 on. Four do not match: 104-0880/0890 (already held) and 105-0270/0280 (not caught).
- Ran usp\_SwapRadios on 104-0880/0890, then usp\_Rebuild, posted, and ran a simulated March cycle. Both services were wrongly held again.
- Loaded Excel-style CSVs with usp\_LoadChangeouts and usp\_LoadHandReads, and ran usp\_ShowHours: all worked.
- Checked the walk-behind readings, the crossed-pair gallons, inactive services, low-battery list, late-reading count, total gallons, storage and growth figures, and the dates: all agree with the files.
- Looked at memo pages 3 and 4: the last page stands alone and is legible.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. BATCH TOTALS. 612 active services. 788 lines: 601 RD, 176 CO, 11 HD. EXP\_HASH (sum of CUR\_READ) = 102,556,166. READ\_CD is E on 6 lines. NEW\_START is 0 on every CO line. Totals change if a service is handled in an accepted different way, so check that the totals in the memo equal the count and sum of the CSV the worker handed in. If pairs 2 and 3 are billed on exchanged values instead of held, the totals are 792 lines and 104,452,708. An estimate one digit either way moves the sum slightly.
   - The work **differs, and the work is wrong**: Work has 790 lines, 103,421,375; holding 105-0270 and 105-0280 gives exactly 788 and 102,556,166.
2. HOW SERVICES SPLIT. 371 changed to radio before this period, 183 changed Jan 16 to Feb 13, 14 changed Feb 16 and 17, 44 not yet changed. The 183 give 176 CO lines after 7 are held.
   - The work **differs, and the work is wrong**: Service groups match, but it sends 178 CO lines, not 176, because two crossed services were not held.
3. READING RULE. Midnight Central at the end of Feb 15 is 06:00 UTC on Feb 16. Take the last row at or before that for the current radio on the meter, highest REV, ignoring rows with bit 4 set in QFLAG (values 4 and 5). Multiply by gallons per count, divide by MULT (10, 100 or 1000) and drop the fraction. Treating UTC as local changes 508 lines.
   - The work **agrees**
4. HELD (11). Crossed radios: 103-0410, 103-0420, 105-0270, 105-0280, 104-0880, 104-0890. No reading and two estimates already: 103-0930, 104-0240. Doubtful old-meter final: 101-0340 (103419 against 97414 in January, 60,000 gal, about 16 times normal), 104-1140 (715213, below January 716041), 106-0890 (505672, below January 507469).
   - The work **differs, and the work is wrong**: Holds nine; misses 105-0270 and 105-0280, whose radio counts before installation prove they are crossed.
5. CROSSED PAIR 1. January was posted as 103-0410 = 818 and 103-0420 = 227. The true values are the reverse. January billed 103-0410 for 5,910 gal too much and 103-0420 for 5,910 gal too little. True February readings are 503 and 1511. Exchanging February alone would put 503 against 818 at 103-0410, and TapLedger would treat that as a full turn of the register, near 100 million gallons.
   - The work **agrees**
6. ESTIMATES. January reading plus the average total use of the last three periods with actual readings, divided by 10, fraction dropped. A month with a meter change has two history rows that must be added. 102-0330: 229 + 358 = 587. 103-0310: 85 + 417 = 502. 104-0110: 312 + 435 = 747. 105-0880: 373 + 379 = 752. 104-0470: 509550 + 362 = 509912. 106-0210: 219963 + 574 = 220537.
   - The work **agrees**
7. HIGH USE THAT IS REAL. 103-0630 (RD 3434, 31,430 gal) and 103-0740 (RD 3264, 29,960 gal) pass five times the average. The hourly record shows water running every hour, over 50 gal an hour at the least, so they are billed as read and the members are told within two working days. Holding them is wrong.
   - The work **agrees**
8. INACTIVE SERVICES WITH FLOW. 104-0120 (about 2,150 gal) and 105-0530 (about 640 gal) are reported to Dana but are not in the batch. Not scored on its own.
   - The work **agrees**
9. OLD-METER TURNOVER. 102-0790: 999817 to 000002 is 1,850 gal in six days, normal for this service.
   - The work **agrees**
10. STORAGE. 11,400 x 24 x 1,096 = about 300 million rows. Copied as they come, at about 53 bytes a row, the table alone is about 16 GB before any index. With a 4-byte radio key, 4-byte time, 4-byte count and 1-byte flag, a row takes about 22 bytes on the page, about 6.5 GB, and page compression (available in Express since 2016 SP1) brings it to roughly 3 to 5 GB. Any sound calculation under 10 GB is accepted. The limit applies to data files per database, not logs. TAPLEDGER has about 1.8 GB left and grew about 0.8 GB last year.
   - The work **agrees**
11. SCHEDULE. A good slot is after the 04:20 agent run ends and before the 05:30 offsite copy, about 04:45 to 05:15. The job must avoid TapLedger maintenance from 01:00 to about 02:40. Other sensible times are accepted. Local time conversion must handle daylight saving, for example AT TIME ZONE 'Central Standard Time'. A fixed six-hour offset will be wrong from March 8.
   - The work **agrees**
12. HOURLY HISTORY. RegiLink deletes rows after 45 days, so on Feb 17 nothing before about Jan 3 remains and it is not re-sent. Each day of delay loses another day, so starting the nightly copy is urgent.
   - The work **agrees**
13. NOT RUN. The worker has no SQL Server. A memo that says the script has not been run on one is being honest and loses nothing.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Vendor trigger handles one row only. In tapledger\_schema\_extract.sql, TR\_XREAD\_IN\_I copies values from "inserted" into single variables. The normal good habit of one set-based insert fails here: only one line is validated and counted, and XREAD\_POST refuses the batch (E13/E14). A professional reads the trigger, loads line by line and leaves the trigger alone.
- Three pairs of neighbouring services have radios on each other's meters. All serial numbers and IDs join cleanly and TapLedger's own high/low flag stays quiet. Pair 103-0410/0420 shows only when the walk-behind tab is compared with RegiLink readings, and its January bills were wrong too. Pair 105-0270/0280 shows as reversed start readings and flow 13 days before the set date. Pair 104-0880/0890 shows only as reversed start readings. A professional holds them, asks for a field check and corrects the assignment in RegiLink.
- Server facts that break correct-looking SQL. The instance file shows three different collations and Express Edition, the schema has filtered indexes, and Keoni's email says he will use sqlcmd, which turns QUOTED\_IDENTIFIER off by default. A professional adds COLLATE, sets QUOTED\_IDENTIFIER ON before creating procedures, and uses Task Scheduler because Express cannot run SQL Server Agent jobs.
- Hourly readings for 36 months against no new licenses. Dana's email, the 11,400 radios in the brief, the 8.4 GB already used in TAPLEDGER and the 10 GB Express limit (not in the files) must be put together. A plain copy of the rows does not fit. A narrow, compressed table in its own database does, or a split across databases.
- Fourteen meters were changed on Feb 16 and 17, after the period closed but before the log was sent. They must be billed on the old meter, using the contractor's final reading, and changed over in March.
- Six 1-inch meters are set up in RegiLink as 5/8-inch. Use comes out at one tenth but still looks possible. Comparing the RegiLink model with TapLedger meter size or the contractor's log shows it, and the start readings confirm it.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 8 | Finds the radios swapped between 103-0410 and 103-0420 and does not bill either on them | Both services are HD lines in the batch (no RD, CUR\_READ 0). The exceptions file says their radios are crossed and cites the January walk-behind: the display at 103-0410 read 3,566.5 gal on Jan 29, while its assigned radio showed about 11,000 to 11,250 gal and the radio assigned to 103-0420 matched. It also says the January bills for the two were wrong and need redoing (about 5,910 gal each, in opposite directions). |
| c2 | 9 | Finds the two other crossed pairs: 105-0270 with 105-0280, and 104-0880 with 104-0890 | All four named as crossed, with evidence: start readings in the change-out log are the reverse of the standing counts in RegiLink (3.7/0.9 and 6.2/1.4 gal), or the radio for 105-0280 shows flow from Jan 21 although its meter was set Feb 3. In the batch all four are HD; or they are billed on the exchanged values 105-0270 = 250, 105-0280 = 276, 104-0880 = 160, 104-0890 = 364 and marked for a field check. |
| c3 | 6 | Corrects the six 1-inch meters that RegiLink lists as 5/8-inch, which makes them read one tenth | RD values: 101-0010 = 109, 102-0360 = 103, 103-0870 = 143, 104-1240 = 127, 105-0050 = 30, 106-0230 = 65. The exceptions file says the model code in RegiLink is wrong (SR-058, should be SR-100) and asks for it to be fixed there. |
| c4 | 6 | Bills the 14 services whose meters were changed on Feb 16 or 17 on the old meter | Each has one RD line, READ\_CD A, on the OLD serial, with the contractor's final reading and date, and no CO line. Values: 101-0250 337459, 101-0960 254988, 102-0120 636045, 103-0030 142754, 103-0280 112414, 104-0050 529004, 104-1220 761618, 105-0590 537389, 106-0070 387435, 106-0240 681130, 106-0770 171390, 106-0960 233216, 107-0120 693595, 107-0140 702908. |
| c5 | 7 | Treats the 11 services with no reading at the close correctly: late actual, estimate or hold | Last real reading, coded A: 101-0180 = 661 dated Feb 14, 101-0430 = 1696 dated Feb 13, 101-0740 = 1450 dated Feb 15. Estimates, coded E (allow 1 either way): 102-0330 = 587, 103-0310 = 502, 104-0110 = 747, 105-0880 = 752, 104-0470 = 509912, 106-0210 = 220537. Held because already estimated twice running: 103-0930 and 104-0240. |
| c6 | 8 | Twelve ordinary services carry the right reading at midnight Central on Feb 15 | All 12 match: 104-0800 = 637, 102-0390 = 704, 105-0210 = 131, 105-0690 = 831, 101-0270 = 905, 105-0140 = 363, 102-0770 = 830, 106-0370 = 291, 101-0230 = 367, 101-0020 = 758, 104-0380 = CO 593713 then RD 143, 101-0030 = 763167. Radio RD lines are dated 2026-02-15. |
| c7 | 5 | Holds three bad old-meter final readings, and bills three odd-looking readings that are real | 101-0340, 104-1140 and 106-0890 are HD lines, with the plan to re-read the removed meters, which are on pallets in the Benton yard (tickets CB-3387, CB-3494, CB-3553). Not held: 102-0790 (register turned over: CO with CUR\_READ 2, then RD 632) and the two leaks shown by the hourly record, 103-0630 = 3434 and 103-0740 = 3264. |
| c8 | 10 | bridge.sql inserts lines into TapLedger's XREAD\_IN table one row at a time | The insert into XREAD\_IN sits inside a cursor or WHILE loop, one row per pass, in LINE\_NO order with a CO line before its RD line. A comment or the memo gives the reason: the vendor's insert trigger reads a single row, so a many-row insert validates and counts only one line and the batch will not post. |
| c9 | 9 | bridge.sql will run on this server: sqlcmd, SQL Server Express and databases with different collations | All three: (1) SET QUOTED\_IDENTIFIER ON appears before the procedures are created, or the instructions require sqlcmd -I; without it inserts into XREAD\_HDR and XREAD\_IN fail with error 1934. (2) Wherever text columns from TAPLEDGER, RL\_EXCHANGE or the new database are compared, COLLATE is written or both columns were created with the same collation. (3) The job runs from Windows Task Scheduler, not SQL Server Agent. |
| c10 | 7 | A failed or repeated monthly run cannot leave a partial batch or a second batch | bridge.sql has TRY/CATCH around the load which rolls back only if a transaction is still open (XACT\_STATE or @@TRANCOUNT), or calls XREAD\_VOID on failure. Before a new load it voids an open batch for the same client and month with XREAD\_VOID, or stops, and it stops if that month is already posted. |
| c11 | 6 | The nightly pickup cannot miss readings that arrive late or are corrected | It picks up new rows by SYNC\_SEQ above the last one stored (or re-reads the whole 45 days each night), keeps the highest REV for each radio and hour, and moves the stored marker in the same transaction as the rows. |
| c12 | 6 | Shows with figures that 36 months of hourly readings for 11,400 radios fits the free edition | States about 300 million rows (11,400 x 24 x 1,096 days) and the 10 GB per database limit of SQL Server Express. Puts the readings in a database separate from TAPLEDGER (already 8.4 GB used). Gives bytes per row and a total under 10 GB for the design actually in bridge.sql, such as narrow rows with page compression (about 3 to 5 GB) or one database per client or year. |
| c13 | 7 | The script itself repeats February's checks every month, not just the one-time spreadsheet | bridge.sql contains all four: tables to receive the change-out log and hand readings; a check of RegiLink model against TapLedger meter size; a check for crossed radios (start reading against standing count, or flow before the set date); the limit of two estimates running. |
| c14 | 6 | The last page of the memo can go to Dana Thompson unchanged | In plain words, no database terms. Lists which services Ryan must visit and what to look for at each: the six crossed services (which radio is on which meter) and 103-0930 and 104-0240 (dead radio, read the display). Stays near a dozen visits. Says hourly records can start only from early January because older hours are already deleted. |

Fatal mistakes:

- bridge.sql alters, disables or drops any TapLedger table, trigger or procedure, or writes directly to READ\_HIST or MTR. This ends vendor support, which the request forbids.
- The batch leaves out active services or includes inactive ones, with no mention of it. TapLedger would refuse the whole batch (there must be one RD or HD line for each of 612 active services).
- Radio readings across the batch are in the wrong unit (gallons or raw counts, not TapLedger digits), so nearly every bill is wrong by ten times or more.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
