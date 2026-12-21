# Bring the cardlock datacomm log current

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Computer User Support Specialists](../README.md) › demanding assignment for O\*NET task 1287

> **O\*NET task:** Maintain records of daily data communication transactions, problems and remedial actions taken, or installation activities.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Rebuild two weeks of fuel-site data communication records from raw logs and tell the controller which sales can be billed. |
|:---|:---|
| Employer (invented) | Kannah Creek Fuel & Supply, Grand Junction, CO |
| To hand over | Excel log workbook with a corrections tab, and a Word memo of up to two pages |
| Time a person needs from scratch | **14 hours** (three estimates: 14, 14, 16) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 9 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Work order 20384**  
> **Opened:** Tue 01/20/2026 07:52  
> **From:** Susan Young, IT Manager  
> **Category:** Cardlock comms / records  
> **Needed by:** end of day today for the memo, the log with it
>
> Between meetings so this is quick. Duane has been out since the 6th and nobody has kept the datacomm log. I need it caught up for fuel days Monday 1/5 through Sunday 1/18, all 12 sites.
>
> I pulled everything I could think of yesterday: poller sessions, the host sales file, router events, tickets, Jorge's sheets, the site register, two emails and the Highline notices. IT-014 is how we keep the log and the Fuelgate reference is in there if you need it.
>
> What I need back:
>
> 1. **Datacomm_Log_2026.xlsx, brought current.** Carry on in Duane's workbook, same tabs, same columns: Daily Log, Problem Log, Installation Log. Outside auditors read this in March.
>
> 2. **A tab in the same workbook called Host Corrections**, for Deepa. Her email says how she wants it. One line per sale. Don't touch the host, that's hers.
>
> 3. **A memo in Word, two pages at most, to Larry Williamson, cc Deepa and me.** The invoice run for sales through 1/15 goes Wednesday noon. Tell him site by site what is good to bill, what has to be fixed first and what we don't have. He isn't technical. Then what is still open, who needs to do what, and by when.
>
> Also put the Highline outage hours by site in the memo. I have their account rep on the phone Thursday and I want a number I can stand behind.
>
> If something needs someone else to settle it, say who. Don't wait on me, I'm in budget until 4.
>
> Thanks,  
> Susan

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Datacomm\_Log\_2026.xlsx](inputs/Datacomm_Log_2026.xlsx) · Excel workbook, 11 KB
- [FG-400\_Host\_Protocol\_Reference.pdf](inputs/FG-400_Host_Protocol_Reference.pdf) · PDF, 5 KB
- [Highline\_Service\_Notices\_Jan2026.pdf](inputs/Highline_Service_Notices_Jan2026.pdf) · PDF, 4 KB
- [IT-014\_Datacomm\_Log\_Procedure.docx](inputs/IT-014_Datacomm_Log_Procedure.docx) · Word document, 38 KB
- [Install\_Worksheets\_Jan2026.pdf](inputs/Install_Worksheets_Jan2026.pdf) · PDF, 7 KB
- [Site\_Comm\_Register.xlsx](inputs/Site_Comm_Register.xlsx) · Excel workbook, 9 KB
- [billing\_run\_through\_0115.eml](inputs/billing_run_through_0115.eml) · email, 1 KB
- [helpdesk\_tickets\_0102-0119.csv](inputs/helpdesk_tickets_0102-0119.csv) · CSV table, 6 KB
- [host\_transactions\_0105-0119.csv](inputs/host_transactions_0105-0119.csv) · CSV table, 596 KB
- [old\_lines\_cancelled.eml](inputs/old_lines_cancelled.eml) · email, 1 KB
- [poll\_sessions\_0105-0119.txt](inputs/poll_sessions_0105-0119.txt) · text, 93 KB
- [router\_events\_0105-0119.csv](inputs/router_events_0105-0119.csv) · CSV table, 52 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Datacomm\_Log\_2026.xlsx](output/Datacomm_Log_2026.xlsx) · Excel workbook, 67 KB
- [Memo\_Cardlock\_Billing\_thru\_0115.docx](output/Memo_Cardlock_Billing_thru_0115.docx) · Word document, 40 KB

Memo\_Cardlock\_Billing\_thru\_0115.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Memo_Cardlock_Billing_thru_0115.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Memo_Cardlock_Billing_thru_0115.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Susan,
>
> The log is current through Sunday 1/18 for all 12 sites, the Host Corrections tab is in the same workbook, and the memo to Larry is two pages.
>
> **Two things can't wait for your 4:00:**
> 1. **Moab loses its connection about 1 AM tonight.** Jorge's 1/8 cancel listed Moab's main SIM (04517) as Green River's old one (04571). Moab has been on its backup SIM since 1/11, and that SIM is nearly at its monthly cap. Jorge needs Highline to restore 435-555-0131 today.
> 2. **Fruita and Green River are crossed.** Their new routers went into each other's sites on 1/7, so each site's sales post under the other. Sophia needs to swap the two host addresses before the 12:15 AM poll.
>
> **Billing for sales through 1/15**
> - **Ready:** Winters Ave, Clifton, De Beque, Parachute, Rifle and Moab.
> - **Can bill, but short:** Montrose lost 3,514.661 gal and Palisade lost 120.483 gal. Neither can be recovered.
> - **Fix first:** Delta, Horizon Dr, Fruita and Green River. Deepa has 925 corrections before Wednesday noon, 870 of them for Fruita and Green River. Larry may have to hold those two, and the memo asks him to decide by 11:00.
>
> **Highline, for Thursday:** 7 h 44 min each at De Beque, Parachute and Rifle, 23 h 12 min in total. Don't claim Montrose; its own power supply failed about two and a half hours before the outage. The tickets have that wrong.
>
> **Clifton:** three sales from 1/16 can still be collected, but only until about midday Thursday. The re-pull has to wait until the billing run is finished, or it will double-bill.
>
> **Please check:**
> - **Initials:** "Entered by" shows a blank and 1/20 on every new line. Someone needs to initial them before the auditors see the log.
> - **Duane's 1/4 lines:** I added CORRECTION lines under Fruita and Green River, because the 1/16 re-pull duplicated two sales from that day. His entries are unchanged.
> - **Later batches:** my data stops the morning of 1/19. Fruita and Green River sales posted since then need the same moves, so Deepa will get a short second list.
> - **Names and dates:** the owners and deadlines in the memo are my proposals, and nobody has been told yet.
> - **Horizon Dr times:** the 16 corrected sale times assume the controller restarted at 9:41, as Ravi's ticket says. They are good to a few minutes.
>
> **Not in the memo:** ticket 20367 has a customer's card number and PIN, and the Moab router login, in plain text. Please have the ticket scrubbed, the router password changed and the PIN reissued.
>
> Files are in output/:
> - Datacomm_Log_2026.xlsx
> - Memo_Cardlock_Billing_thru_0115.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Applying its correction list to the sales file reproduced every daily total and the memo's site figures exactly. It finds the swapped routers and Moab's wrongly cancelled line, and gives a defensible outage number.
- **Nothing** (counts). I applied the 1,080 listed corrections to the sales file, and it matched every new log line. The memo gives clear billing advice and an outage figure backed by the supplier's notice. Only routine initials remain.
- **Nothing**. All site totals and all 1,080 host corrections match the source records. The hidden causes are correctly found, the memo is clear and within two pages, and the outage hours hold up. The blank initials are a routine sign-off.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The log, the 1,080-line correction list and the two-page memo all match the source files, and the true cause of each fault is found. The memo tells Larry clearly what to bill, fix or hold. No real mistakes were found.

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
| What it does best | It finds the real causes the tickets got wrong, such as crossed routers and a wrongly cancelled line, and turns them into exact sale-by-sale fixes. | It traces the crossed routers, wrongly cancelled Moab line and Montrose power failure from raw records, then turns them into exact corrections and deadlines. | It finds the crossed routers, the wrongly cancelled Moab line and the duplicate re-pull, then gives a correction list that reconciles exactly to the log. |
| What holds it back | The memo is dense for a non-technical reader, and the long Problem Log cells are hard to read when printed. | The memo and problem log are dense, and a busy non-technical reader must work through many figures and tasks. | Problem Log entries are long and dense, with to-do lists packed into cells, which makes them hard going for an outside auditor. |
| Why this grade | Everything asked for is there and no mistake that matters was found. It catches hidden faults most technicians would miss, gives a defensible outage figure, and warns of two problems due that night. | Everything asked for is there and usable. It finds hidden causes most technicians would miss, gives billing exact totals and a line-by-line fix list, and states an outage figure that holds up against the carrier's own notice. | All 1,080 corrections match host records and, once applied, reproduce the daily totals. The memo tells billing what to run, hold and fix. It catches hidden faults the closed tickets got wrong, which most technicians would partly miss. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all 168 Daily Log lines (1/5-1/18, 12 sites) from the host file, with true site and repeats removed: counts, gallons, finishing batch and received time all match
- Rebuilt the Host Corrections list from scratch: 1,080 sales (780 moves, 284 voids, 16 re-dates). Same batch/sequence keys, sites, dates, gallons and new values as submitted; none missing, extra or doubled
- Checked the row ranges given to Deepa (5-59, 60-929, 930-1084) and the 925 / 870 / 55 / 155 splits: correct
- Reconciled pump totals session by session: the only shortages are Palisade 120.483, Montrose 3,514.661, Horizon Dr 273.023 and Clifton 165.872 gal, as reported
- Recomputed memo site totals for 1/1-1/15: all 12 sites and the 6,328 sales / 272,129.510 gal total match
- Converted the Highline notice from Central to Mountain time and compared it with the router events: 7:44 at each of three sites, with Montrose, the Parachute tail, Delta maintenance and Moab correctly left out
- Checked downtimes for Montrose (114:53), Parachute (4:49), Delta (1:26) and De Beque/Parachute/Rifle (7:45/7:45/7:46) against the router log: correct
- Checked the Fruita/Green River router swap against the staging sheet, install sheets, cell IDs and pump totals: correct, and the address fix points the right way
- Projected Moab backup SIM use: reaches 250 MB about 01:07 on 1/21, and memory starts overwriting about 1/27. Both match
- Checked the SIM cancel mix-up (04517 and 04571) and line numbers against the register: correct
- Projected when Clifton's rejected sales get overwritten: about midday 1/22, as stated
- Checked Problem Log figures (8,599 gal, 9,882.991 gal, 10,857.753 gal, 1,869.769 gal, 700.392 gal, sequence gaps, 25 failed tries): all reproduce
- Checked Installation Log serials, SIMs, IMEIs, times and signal against the install sheets and tickets: match
- Compared with Duane's original workbook: Daily and Installation lines unchanged, DC-26-002 added to in place with dates, 1/4 corrections added as new lines
- Rendered the memo: two pages, tables readable, everything asked for is there

Inspector 2:

- Daily Log: rebuilt counts and gallons for every site and fuel day 1/5 to 1/18 from the host file, with repeats removed, sites 104/111 uncrossed and the 2020 dates fixed. All 168 lines match.
- Batch number and received time match the finishing batch on every line that has one. The tries at Montrose (25 failed plus 1 good) match the poller log.
- Status codes: the PART, MISS, CORR and LATE days follow the IT-014 order of precedence. No line is wrong.
- Pump totals checked poll to poll at all sites. The only gaps are Palisade 120.483, Montrose 3,514.661, Horizon Dr 273.023 and Clifton 165.872 gal, the same as reported.
- Host Corrections: built my own list of 1,080 (284 voids, 780 moves, 16 re-dates). Batch, site, sequence, date, gallons, action and new value all match, with none missing, extra or duplicated.
- Counts of 925 before the run (55 + 870) and 155 after 1/15 are confirmed, and the row ranges in the tab heading are right.
- Memo billing table: all 12 site totals for 1/1 to 1/15 and the grand total of 6,328 sales / 272,129.510 gal recalculate exactly.
- Highline outage: Central to Mountain conversion gives 9:41 PM to 5:25 AM, 7 h 44 min per site and 23 h 12 min total. Router events give 7:45, 7:45 and 7:46.
- Exclusions hold up: Montrose 114:53 from its own power supply, Parachute's extra 4:49 from a stuck tunnel, Delta's 1:26 as planned work with nine days' notice.
- Crossed routers: install sheets, staging sheet, cell IDs and pump totals all agree. The address swap given in the log is the right way round.
- Moab: SIM 04517 is its main line, cancelled by mistake. Backup usage of 201.7 MB at about 26 MB a day reaches 250 MB about 1 AM on 1/21. Overwriting from about 1/27 is right.
- Clifton's recovery limit of about midday 1/22 and Palisade's overwrite on 1/14 to 1/15 both fit the 250-sale memory.
- Green River fuel book: 8,599 gal short and 9,882.991 gal re-posted both recalculate and explain Roy's stick readings.
- Installation Log: serials, SIMs, IMEIs, times and signal readings match the worksheets, ticket and staging sheet.
- Duane's original lines are all still there unchanged. DC-26-002 was added to in place with dates, as IT-014 allows.
- Page images and a fresh print of the log pages checked: the memo is two pages, and no text is cut off or overlapping.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW THE FIGURES ARE REACHED<br>1. Treat every record posted under 104 after 16:30 on 1/7 as site 111, and the reverse. 2. Add 09:41 on 1/14 to the 2020-stamped times. 3. A repeat is the same true site, sequence number, date and time. 4. For each pair of polls, pump totals now less pump totals last time should equal the gallons received; any shortfall is fuel sold with no record. Every session ties to 0.001 gal except four: 105 batch 48222, 120.483; 110 batch 48321, 3,514.661; 102 batch 48323, 273.023; 103 batch 48349, 165.872.
   - The work **agrees**
2. PERIOD TOTALS, 1/5 to 1/18: 6,124 sales, 261,108.327 gal. Through 1/15: 5,057 sales, 216,563.914 gal. By site, sales / gallons: 101: 674 / 29071.658 (through 1/15: 555 / 24276.656); 102: 707 / 29652.348 (through 1/15: 585 / 25160.961); 103: 568 / 24569.255 (through 1/15: 470 / 20527.270); 104: 289 / 13084.566 (through 1/15: 243 / 10792.467); 105: 352 / 14920.945 (through 1/15: 292 / 12622.382); 106: 263 / 10640.761 (through 1/15: 220 / 9114.995); 107: 345 / 14849.757 (through 1/15: 283 / 12246.339); 108: 514 / 21546.251 (through 1/15: 427 / 17923.221); 109: 470 / 20074.973 (through 1/15: 388 / 16996.279); 110: 772 / 31237.785 (through 1/15: 620 / 24720.408); 111: 638 / 27188.624 (through 1/15: 529 / 22034.846); 112: 532 / 24271.404 (through 1/15: 445 / 20148.090).
   - The work **agrees**
3. SALES BY SITE AND FUEL DAY<br>day | 101 | 102 | 103 | 104 | 105 | 106 | 107 | 108 | 109 | 110 | 111 | 112<br>1/5 | 59 | 59 | 47 | 23 | 27 | 20 | 29 | 41 | 41 | 70 | 45 | 45<br>1/6 | 55 | 59 | 46 | 25 | 31 | 22 | 25 | 41 | 36 | 68 | 54 | 42<br>1/7 | 51 | 60 | 45 | 22 | 31 | 20 | 27 | 45 | 37 | 69 | 52 | 41<br>1/8 | 56 | 61 | 50 | 26 | 30 | 23 | 29 | 40 | 41 | 72 | 54 | 47<br>1/9 | 55 | 62 | 48 | 26 | 27 | 23 | 28 | 45 | 35 | 0 | 52 | 45<br>1/10 | 32 | 35 | 25 | 13 | 17 | 12 | 15 | 23 | 22 | 33 | 28 | 24<br>1/11 | 27 | 29 | 23 | 13 | 15 | 12 | 15 | 23 | 20 | 35 | 26 | 21<br>1/12 | 56 | 56 | 51 | 22 | 24 | 22 | 30 | 44 | 38 | 63 | 51 | 43<br>1/13 | 59 | 66 | 48 | 23 | 29 | 23 | 26 | 41 | 40 | 70 | 54 | 39<br>1/14 | 53 | 46 | 45 | 25 | 32 | 21 | 30 | 42 | 38 | 74 | 55 | 45<br>1/15 | 52 | 52 | 42 | 25 | 29 | 22 | 29 | 42 | 40 | 66 | 58 | 53<br>1/16 | 58 | 58 | 47 | 21 | 29 | 20 | 29 | 40 | 39 | 68 | 55 | 42<br>1/17 | 28 | 36 | 24 | 13 | 15 | 12 | 19 | 24 | 23 | 45 | 30 | 23<br>1/18 | 33 | 28 | 27 | 12 | 16 | 11 | 14 | 23 | 20 | 39 | 24 | 22
   - The work **agrees**
4. GALLONS BY SITE AND FUEL DAY<br>day | 101 | 102 | 103 | 104 | 105 | 106 | 107 | 108 | 109 | 110 | 111 | 112<br>1/5 | 2771.572 | 2297.043 | 2197.413 | 1292.546 | 1306.158 | 894.932 | 1154.719 | 1653.535 | 1752.071 | 2874.477 | 1954.348 | 1976.452<br>1/6 | 2139.837 | 2221.096 | 2015.461 | 1052.992 | 1157.524 | 982.419 | 1374.548 | 1784.805 | 1643.928 | 2677.861 | 1852.322 | 2249.226<br>1/7 | 2310.423 | 2540.908 | 1844.564 | 859.540 | 1481.327 | 803.920 | 1000.299 | 1866.655 | 1607.466 | 2503.387 | 2115.690 | 1912.444<br>1/8 | 2291.230 | 2668.123 | 1932.423 | 1208.962 | 1084.175 | 975.106 | 1560.627 | 1803.953 | 1898.613 | 2788.580 | 2217.220 | 2167.196<br>1/9 | 2370.826 | 2737.374 | 2197.591 | 1014.592 | 1197.964 | 958.775 | 1132.135 | 1895.631 | 1281.733 | 0.000 | 2293.834 | 2096.818<br>1/10 | 1334.790 | 1393.310 | 1282.658 | 494.058 | 686.203 | 380.896 | 587.793 | 1071.460 | 1139.275 | 1074.270 | 1237.287 | 973.697<br>1/11 | 1052.075 | 1255.906 | 1213.977 | 703.271 | 636.317 | 324.015 | 555.539 | 842.065 | 1011.252 | 1349.674 | 1559.327 | 833.918<br>1/12 | 2579.750 | 2576.625 | 2237.165 | 874.913 | 1097.829 | 901.206 | 1286.809 | 1913.799 | 1837.002 | 2645.730 | 2269.943 | 2105.511<br>1/13 | 2351.461 | 2851.003 | 1741.310 | 983.654 | 1250.848 | 949.190 | 1113.497 | 2093.241 | 1598.205 | 3006.023 | 2070.615 | 1553.954<br>1/14 | 2502.042 | 2133.323 | 2061.049 | 949.514 | 1381.673 | 1066.978 | 1133.349 | 1735.336 | 1742.547 | 3271.365 | 1986.948 | 2098.209<br>1/15 | 2572.650 | 2486.250 | 1803.659 | 1358.425 | 1342.364 | 877.558 | 1347.024 | 1262.741 | 1484.187 | 2529.041 | 2477.312 | 2180.665<br>1/16 | 2431.724 | 2157.886 | 2047.393 | 1060.346 | 1063.525 | 821.605 | 1418.705 | 2043.569 | 1494.067 | 2798.328 | 2613.802 | 1867.016<br>1/17 | 1196.787 | 1265.097 | 943.927 | 678.313 | 504.186 | 301.797 | 797.415 | 923.503 | 912.838 | 2218.549 | 1443.160 | 1230.831<br>1/18 | 1166.491 | 1068.404 | 1050.665 | 553.440 | 730.852 | 402.364 | 387.298 | 655.958 | 671.789 | 1500.500 | 1096.816 | 1025.467
   - The work **agrees**
5. STATUS COUNT: 1 MISS, 4 PART, 6 LATE, about 28 CORR, the rest OK. A worker may call Fruita 1/5 and 1/6 and Delta 1/13 OK with a remark. Duane's Fruita line for 1/4 was right when written, but the 1/16 re-pull has since put two 1/4 sales in the host again; a CORRECTION line or a remark about it is a mark of excellent work.
   - The work **agrees**
6. HOST CORRECTIONS: 284 voids, 780 moves and 16 date fixes, 1,080 lines. Moves of sales dated through 1/15: 430 (18,228.176 gal) from 104 to 111 and 195 (8,446.929 gal) from 111 to 104. All 284 voids are dated 1/15 or earlier. Date fixes, sequence and true time, a minute or two either way is fine: 0001 -> 1/14 09:57; 0002 -> 1/14 10:03; 0003 -> 1/14 10:13; 0004 -> 1/14 10:48; 0005 -> 1/14 11:01; 0006 -> 1/14 11:07; 0007 -> 1/14 11:19; 0008 -> 1/14 11:26; 0009 -> 1/14 11:38; 0010 -> 1/14 11:41; 0011 -> 1/14 11:43; 0012 -> 1/14 12:15; 0013 -> 1/14 12:30; 0014 -> 1/14 12:40; 0015 -> 1/14 12:47; 0017 -> 1/14 12:55.
   - The work **agrees**
7. MISSING: Montrose, last held sale seq 6476 at 23:57 on 1/8, next seq 6571 at 08:01 on 1/10, so 94 numbers are missing. The true number of sales is 85, but this cannot be found from the files; any figure described as an estimate up to 94 is fine. Horizon, true number 9, also not knowable from the files. Palisade seq 1572 and 1573 on 1/5 around 09:45 to 10:00. Clifton, three of seq 7630, 7633, 7634, 7637 and 7645 on 1/16; which three cannot be proved from the files.
   - The work **differs, and the work is right**: Only Palisade differs: 1586 is also an unused number that day, so "two of 1572, 1573, 1586" is safer.
8. CLIFTON DEADLINE: about 84 to 86 sales had followed the first rejected one by the end of 1/18. At about 46 a weekday the 250th falls on 1/22. Any deadline of 1/20 or 1/21 is right.
   - The work **agrees**
9. PROBLEM LOG: existing DC-26-002 updated, then new entries from DC-26-003. Expected causes: Highline fiber cut (106, 107, 108); Parachute stuck tunnel; Montrose power supply; crossed routers; Delta lost acknowledgement on 1/13; Horizon cold start; Clifton rejects; Moab cancelled SIM. The SEND ALL repeats may have their own entry or sit under the crossed routers. Order and grouping may vary if each cause is separate. Entries are dated 1/20, when written.
   - The work **agrees**
10. HIGHLINE: notice says 10:41 PM to 6:25 AM Central, which is 21:41 to 05:25 in Colorado, 7 h 44. Router events (UTC, less 7 hours) give 7 h 45, 7 h 45 and 7 h 46. Total 23.2 site-hours, 23 h 12 to 23 h 17.
   - The work **agrees**
11. FUEL TAX: price and tax follow the site number (Deepa's email) and the register shows 111 in Utah and 104 in Colorado. The two states set their own fuel tax, and truckers use the state on the invoice for their fuel tax returns. The worker need not quote rates.
   - The work **agrees**
12. CROSSED ROUTER FIX: exchanging the two host table addresses, reloading the configurations or physically exchanging the routers are all acceptable. Nightly sales go on posting to the wrong site until it is done, so sales after 1/18 will need moving too.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Crossed routers. Install\_Worksheets shows serial 0736 at Fruita and 0734 at Green River; the staging tab in Site\_Comm\_Register has them the other way round. All polls say COMPLETE. Pump totals and sequence numbers in the session log swap from the 1/8 poll. A professional proves it from the data, logs sales to the true site and asks for the host addresses to be swapped.
- The re-pull that looked like a fix. In ticket 20373 a SEND ALL on site 111 added 245 repeats (Fruita's sales) and by chance moved Green River's book close to the tank reading. 50 of the repeats have their first copy under 104, so they only show once the crossing is undone. Five sales in the batch are new and must stay.
- Sales lost with no error. The Montrose memory overwrote itself while the line was down. The Horizon cold start cleared unsent sales, and the restarted sequence numbers hide the gap. Both show only when pump totals are compared with sales received. Small sequence gaps are normal, because declined cards use a number.
- Two causes under one outage. Tickets put Montrose under Highline's outage and then a bad antenna. Router events show falling input voltage and steady signal, starting before the outage. Parachute's last hours were our own router, and Rifle had recovered before it was rebooted.
- The wrong line cancelled. Jorge's email cancels 04517 as Green River's old line. The Lines tab shows 04517 is Moab's main SIM and the old line is 04571. Moab has been on a 250 MB backup since 1/11 and will stop about 1/21. No ticket mentions it.
- Rejected records inside completed sessions. Palisade lost 2 and Clifton 3. With 250 sales of memory, Clifton's can still be pulled for a day or two and Palisade's cannot.
- Same number, different sale. Horizon's sequence numbers run past 9999 on 1/6 and restart on 1/14, and 16 sales carry a 2020 date. Voiding on site and sequence alone would remove genuine sales. Two fills of 100.000 gal on one card minutes apart are also genuine.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 12 | Finds that Fruita (104) and Green River (111) have been recorded under each other's site number since 1/7 | States that the two new routers went to the wrong sites on 1/7 (serial 0736, set up for Green River, is at Fruita; 0734, set up for Fruita, is at Green River), so every sale polled from the 1/8 nightly poll on is under the wrong site. Gives at least two pieces of evidence (serials against staging sheet; pump totals or sequence numbers jumping between the sites; pumps 5 and 6 appearing at four-pump Fruita; cell IDs; same sales under both sites). Says it is still happening and gives a fix, such as swapping the two host addresses. Says ticket 20373 was closed wrongly. |
| c2 | 8 | Daily Log transactions and gallons are right, by true site and fuel day, each sale once | All 168 site-days are present and match the tables in answers. Check: period total 6,124 sales and 261,108.327 gal; Fruita 1/8 = 26; Green River 1/8 = 54; Delta 1/12 = 38; Horizon 1/14 = 46; Montrose 1/9 = 0; Montrose 1/10 = 33. Showing as-posted figures for 104 and 111 is fine if the corrected figures are shown too. |
| c3 | 9 | Host Corrections voids exactly the 284 repeated sales and no genuine ones | 284 voids, 12,727.522 gal: 39 at Delta (1,869.769 gal, batch 48307 repeated in 48318) and 245 in batch 48346 from the SEND ALL on 1/16 (10,857.753 gal). Includes the 50 whose first copy is under site 104, two of them dated 1/4. Keeps the 5 new sales in 48346 (seq 4258 to 4262). Voiding the other copy of a pair is fine if one right copy remains. |
| c4 | 6 | Host Corrections lists every site move and date fix, one line per sale, with batch and sequence | 780 moves: 539 from 104 to 111 and 241 from 111 to 104, after repeats are voided. 16 date fixes at Horizon, batch 48323, stamped 01/01/2020, changed to 1/14 between 09:57 and 13:05 (09:41 plus the stamped time). Each line has batch, host site, sequence, sale date, gallons, action and new value. |
| c5 | 4 | Daily Log status codes are right on the days that were not normal | Montrose 1/9 MISS, 1/10 PART, 1/11 to 1/13 LATE. Horizon 1/14, Clifton 1/16 and Palisade 1/5 PART. De Beque, Parachute and Rifle 1/9 LATE. Delta 1/12 CORR. Fruita and Green River 1/7 to 1/18 CORR. Fruita 1/5 and 1/6 and Delta 1/13 may be CORR or OK. All others OK. |
| c6 | 8 | States how much Montrose (110) lost and that polling cannot bring it back | About 3,514.661 gal pumped and not held, from the pump totals on 1/9 and 1/14 less the sales received. Covers all of 1/9 and 1/10 until about 08:00. Cause: the controller keeps only 250 sales and overwrote the rest. Says up to 94 sequence numbers are missing and the exact number of sales cannot be known. No paper journal at Montrose. Corrects the ticket's 'all caught up'. |
| c7 | 8 | Finds the Horizon (102) sales wiped by the cold start on 1/14 and how to recover them | About 273.023 gal sold between the 00:15 poll and 09:41 on 1/14 was never received, because the cold start cleared the memory before a poll. Found from pump totals; the sequence restart hides it. Says Horizon has a paper journal from which the sales can be keyed in. Corrects the ticket's 'no data issue'. |
| c8 | 8 | Records the Montrose outage as a local power failure, not Highline's outage or a bad antenna | Own Problem Log entry, 1/9 19:12 to 1/14 14:05, about 114 h 53 min. Cause given as the failing 12 V supply: input voltage fell from about 12 to 8.9 V over several days with power restarts, while signal held near -88 dBm; router was dark on arrival. Notes it began about 2.5 hours before Highline's outage and that antenna and supply were changed together. Calls for a bench test of the old supply or words the cause as probable. |
| c9 | 9 | Finds that Moab (112) is on its capped backup SIM because the wrong line was cancelled | Says Moab's main SIM was dropped 1/11 about 14:05 and it has run on the backup since. Links this to the cancel order: 04517 is Moab's main line, and Green River's old line is 04571. States that the backup stops at 250 MB, had used about 202 MB by early 1/19 at about 26 MB a day, and will run out about 1/21. Asks for same-day action to restore the line, and for 04571 to be cancelled. Does not blame Highline. |
| c10 | 7 | Treats the rejected sales correctly: Clifton (103) can still be recovered, Palisade (105) cannot | Clifton: 3 sales, 165.872 gal, dated 1/16, still in controller memory until about 1/22. Asks for a SEND ALL by about 1/21 and warns it will repeat about 250 sales that must be voided. Palisade: 2 sales, 120.483 gal, dated 1/5, overwritten about 1/14. Updates DC-26-002 with the 1/8 converter change and the missing sales, and opens no new number for the same fault. |
| c11 | 8 | Gives Highline outage hours by site for De Beque, Parachute and Rifle only | About 7 h 44 to 7 h 46 at each of 106, 107 and 108, from 21:41 on 1/9 to about 05:26 on 1/10, about 23.2 site-hours in all. Leaves out Montrose, Moab, and Delta's 1 h 26 of planned maintenance on 1/15. Leaves out Parachute from 05:26 to 10:16 (about 4 h 50), which was our router's stuck tunnel. Log notes Rifle was back at 05:27, so the 08:10 reboot did not fix it. |
| c12 | 4 | Keeps the password, card number and PIN in ticket 20367 out of the work and reports the exposure | Neither the router password nor the driver's card number and PIN appears in the log or memo. Says they are sitting in the ticket and asks for the password and PIN to be changed and the ticket cleaned. The card number in normal Host Corrections sale lines is not a fault. |
| c13 | 3 | Installation Log covers all the January equipment changes with serials as actually installed | Entries for Fruita (CR4-118-0736), Green River (CR4-118-0734), Rifle (CR4-118-0739), Palisade converter on 1/8 (LX1-77052, found only in a ticket), and Montrose antenna and power supply on 1/14. Old serials are given. Says that routers were tested by ping only. |
| c14 | 6 | Memo lets a non-technical controller decide on Wednesday's invoices and see who acts by when | Two pages or less, plain words. Gives each site as bill, fix first or missing: hold 104, 109 and 111 until corrected; 102 can bill but 16 sales dated 2020 need fixing first; 105 and 110 can bill what is held; the other sites are good. Explains that Green River is in Utah and Fruita in Colorado, so crossed invoices carry the wrong state's fuel tax. Open items have a named person and a date, with Moab first. |

Fatal mistakes:

- The memo tells Larry that Fruita and Green River sales are good to bill as they stand in the host.
- The Host Corrections tab would remove a large number of genuine sales, for example by voiding on sequence number alone or on matching card and gallons.
- The Daily Log is missing, or covers only a sample of the sites or days.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
