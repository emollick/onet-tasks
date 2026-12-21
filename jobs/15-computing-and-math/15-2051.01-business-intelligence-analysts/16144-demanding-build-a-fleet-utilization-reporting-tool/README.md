# Build a fleet utilization reporting tool

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Business Intelligence Analysts](../README.md) › demanding assignment for O\*NET task 16144

> **O\*NET task:** Create business intelligence tools or systems, including design of related databases, spreadsheets, or outputs.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build a database, an interactive Excel workbook and a one-page note that show an equipment rental company how well each branch's machines are used and what they earn. |
|:---|:---|
| Employer (invented) | Pole Mountain Equipment Rental, Inc., Cheyenne, WY |
| To hand over | SQLite database with its build script, Excel workbook, and one-page Word note |
| Time a person needs from scratch | **58 hours** (three estimates: 52, 58, 60) |
| Left for a person after the AI | **65 minutes**, so 98.1% of a person's time is saved (three judges: nothing, nothing, 40 minutes; three more on the confirmed mistakes: 60 minutes, 65 minutes, 65 minutes) |
| Mistakes that matter | **2**, and 1 harmless slip |
| The AI worked for | 26 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Ticket PM-4471** | Reporting request | Opened Thu 12/10/2026  
> **From:** Raymond Howell, VP Fleet & Operations, Pole Mountain Equipment Rental (Cheyenne)  
> **Need by:** Fri 12/18  
> **Subject:** A fleet utilization tool we can all believe
>
> Hey there,
>
> Noah's old October sheet is attached. Every branch manager has a beef with it and I've quit using it. Could you build us something proper?
>
> What I'm picturing is a workbook where any of us picks a branch, a cat-class and a stretch of months, and sees time utilization, dollar utilization and fleet age, how that compares with the same stretch a year earlier, and which units are behind the number. Please figure time and dollar utilization the way ARA and the big public rental companies do. The bank wants to line us up against them. Dollar utilization on rent only, please, so no haul, waiver or fees.
>
> I'd also like a watch list by cat-class that says buy, sell, move or leave alone. My rule of thumb is buy over 70% time utilization and sell under 40%. Start from that and use your head, since I spend real money off this, and show me why for each one.
>
> Put a page in it that answers these for the 12 months through November:
>
> 1. Time and dollar utilization for the company and each branch, and the year before.
> 2. Are our rates up or down on last year, and by how much?
> 3. How old is the fleet, by branch?
> 4. What should I be buying, selling and moving?
> 5. The old sheet had us at 71% for October. What's the real number, and where did the difference come from?
>
> What I need back:
>
> - the database behind it (SQLite), plus the script that builds it from the pulls. Steven runs December through it in January, and he's not a programmer.
> - the workbook (.xlsx) for the branches
> - a one-page note (.docx) I can forward to the branch managers. Plain English: what it says, what's changed from the old sheet, and anything you had to decide.
>
> Amber's email covers the pulls and what will run on whose computer. Judy's GL file is there too, plus the counter handbook, the turndown log and the equipment schedule from when we bought Snowy Range in Laramie.
>
> Thanks a bunch. No need to make it fancy, just make it right and easy to read.
>
> Raymond

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Amber\_pulls\_and\_setup.eml](inputs/Amber_pulls_and_setup.eml) · email, 3 KB
- [Counter\_and\_Yard\_Handbook\_sec4-9.docx](inputs/Counter_and_Yard_Handbook_sec4-9.docx) · Word document, 38 KB
- [GL\_revenue\_by\_branch\_2024-12\_to\_2026-11.xlsx](inputs/GL_revenue_by_branch_2024-12_to_2026-11.xlsx) · Excel workbook, 19 KB
- [Oct 2026 utilization (old sheet).xlsx](inputs/Oct%202026%20utilization%20%28old%20sheet%29.xlsx) · Excel workbook, 62 KB
- [Snowy\_Range\_APA\_Schedule\_2-1b.pdf](inputs/Snowy_Range_APA_Schedule_2-1b.pdf) · PDF, 12 KB
- [YB\_contract\_lines\_2026-11.csv](inputs/YB_contract_lines_2026-11.csv) · CSV table, 60 KB
- [YB\_contract\_lines\_hist\_thru\_2026-10.csv](inputs/YB_contract_lines_hist_thru_2026-10.csv) · CSV table, 1,006 KB
- [YB\_fleet\_master\_2026-11-30.xlsx](inputs/YB_fleet_master_2026-11-30.xlsx) · Excel workbook, 54 KB
- [YB\_invoice\_lines\_2026-11.csv](inputs/YB_invoice_lines_2026-11.csv) · CSV table, 60 KB
- [YB\_invoice\_lines\_hist\_thru\_2026-10.csv](inputs/YB_invoice_lines_hist_thru_2026-10.csv) · CSV table, 1.3 MB
- [YB\_transfers\_and\_shop.xlsx](inputs/YB_transfers_and_shop.xlsx) · Excel workbook, 118 KB
- [turndown\_log\_dec25-nov26.xlsx](inputs/turndown_log_dec25-nov26.xlsx) · Excel workbook, 13 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [fleet\_tool/build\_fleet\_tool.py](output/fleet_tool/build_fleet_tool.py) · Python code, 59 KB
- [fleet\_tool/fleet\_utilization.sqlite](output/fleet_tool/fleet_utilization.sqlite) · SQLite database, 6.8 MB
- [fleet\_tool/fleet\_workbook.py](output/fleet_tool/fleet_workbook.py) · Python code, 48 KB
- [fleet\_tool/last\_run.txt](output/fleet_tool/last_run.txt) · text, 1 KB
- [fleet\_tool/pulls/GL\_revenue\_by\_branch\_2024-12\_to\_2026-11.xlsx](output/fleet_tool/pulls/GL_revenue_by_branch_2024-12_to_2026-11.xlsx) · Excel workbook, 19 KB
- [fleet\_tool/pulls/Oct 2026 utilization (old sheet).xlsx](output/fleet_tool/pulls/Oct%202026%20utilization%20%28old%20sheet%29.xlsx) · Excel workbook, 62 KB
- [fleet\_tool/pulls/turndown\_log\_dec25-nov26.xlsx](output/fleet_tool/pulls/turndown_log_dec25-nov26.xlsx) · Excel workbook, 13 KB
- [fleet\_tool/pulls/YB\_contract\_lines\_2026-11.csv](output/fleet_tool/pulls/YB_contract_lines_2026-11.csv) · CSV table, 60 KB
- [fleet\_tool/pulls/YB\_contract\_lines\_hist\_thru\_2026-10.csv](output/fleet_tool/pulls/YB_contract_lines_hist_thru_2026-10.csv) · CSV table, 1,006 KB
- [fleet\_tool/pulls/YB\_fleet\_master\_2026-11-30.xlsx](output/fleet_tool/pulls/YB_fleet_master_2026-11-30.xlsx) · Excel workbook, 54 KB
- [fleet\_tool/pulls/YB\_invoice\_lines\_2026-11.csv](output/fleet_tool/pulls/YB_invoice_lines_2026-11.csv) · CSV table, 60 KB
- [fleet\_tool/pulls/YB\_invoice\_lines\_hist\_thru\_2026-10.csv](output/fleet_tool/pulls/YB_invoice_lines_hist_thru_2026-10.csv) · CSV table, 1.3 MB
- [fleet\_tool/pulls/YB\_transfers\_and\_shop.xlsx](output/fleet_tool/pulls/YB_transfers_and_shop.xlsx) · Excel workbook, 118 KB
- [fleet\_tool/READ ME FIRST.txt](output/fleet_tool/READ%20ME%20FIRST.txt) · text, 3 KB
- [fleet\_tool/reference/settings.csv](output/fleet_tool/reference/settings.csv) · CSV table, 1 KB
- [fleet\_tool/reference/snowy\_range\_schedule.csv](output/fleet_tool/reference/snowy_range_schedule.csv) · CSV table, 6 KB
- [fleet\_tool/reference/turndown\_words.csv](output/fleet_tool/reference/turndown_words.csv) · CSV table, 1 KB
- [fleet\_tool/RUN\_UPDATE.bat](output/fleet_tool/RUN_UPDATE.bat) · BAT file, 1 KB
- [Fleet\_Utilization\_2026-11.xlsx](output/Fleet_Utilization_2026-11.xlsx) · Excel workbook, 1.2 MB
- [Note\_to\_Branch\_Managers.docx](output/Note_to_Branch_Managers.docx) · Word document, 38 KB

Note\_to\_Branch\_Managers.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Note_to_Branch_Managers.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Raymond,
>
> The workbook, the note for the branch managers and the tool folder for Steven are done. October was really **63.1%**, not 71.1%.
>
> I tested everything in LibreOffice on Linux. It hasn't been opened in Excel or run on Amber's PC yet, so try the workbook at Casper or Gillette (Excel 2016) first. Have Steven do a practice run before January 4. A made-up December pull ran clean here.
>
> **1. Utilization, 12 months through November**
>
> | | Time | Year before | Dollar | Year before | Fleet age, years |
> |---|---|---|---|---|---|
> | Company | 59.0% | 57.2% | 38.7% | 39.6% | 5.7 |
> | Cheyenne | 61.7% | 60.4% | 39.1% | 41.0% | 4.6 |
> | Laramie | 51.3% | 53.7% | 40.7% | 42.5% | 9.8 |
> | Casper | 50.9% | 47.3% | 32.9% | 32.0% | 5.3 |
> | Gillette | 69.9% | 69.6% | 44.3% | 46.6% | 5.5 |
> | Scottsbluff | 55.8% | 53.0% | 37.4% | 37.8% | 5.9 |
>
> Rent ties to Judy's 4010 plus 4015. The only timing difference is \$25,055 of late call-off paperwork in October, which reverses in November.
>
> **2. Rates:** Up 2.9%, but a day on rent brings in 3.8% less. Rentals got fewer and longer, so more days went out at the 4-week rate.
>
> **3. Fleet age:** It's in the table. The Snowy Range machines are in at their real age and what they cost new, which is why Laramie is at 9.8.
>
> **4. What to do**
> - **Buy:** 4 compact track loaders (about \$308,000), 6 heaters (\$95,000) and 3 ground thaw units (\$174,000). Those prices are what our last few cost, not quotes. Heaters and thaw units that can't get here by early January can wait for fall.
> - **Sell:** 6 backhoes and 5 RT forklifts, maybe \$160,000 going by our own past sales.
> - **Move:** 3 10K telehandlers from Casper to Gillette. The 10 machines you moved that way last spring went from 48% to 86%.
> - **Don't buy 19' scissors.** They show 73%, but 22 of them are on the Bison Mesa job at \$300 for 4 weeks. Without that job they run 60%.
>
> **5. Where October's 8 points went**
> - Counting machines as on rent after the call-off: 5.4 points
> - Leaving shop machines out of the fleet: 2.5
> - Call-offs keyed late: 1.3
> - Counting re-rents as ours: 0.7
> - Weighting by cost, the way the public companies do, adds back 1.9.
>
> **Before you spend money or call the bank**
> - **Ask the counters about the turndowns.** On 71 of the 132 for track loaders and heaters, our records show one sitting in that same yard. The buys still work if only half those rentals were real.
> - **Find out when Bison Mesa ends.** Those 22 scissors all come home at once.
> - **Check the bank's comparison.** Ours is rent only. With haul, waiver and the environmental fee it would be 47.5%. I worked from the usual ARA and public-company definitions and couldn't look up current filings.
>
> November's 62.5% will probably slip a little as late call-offs get keyed. Branch numbers follow the machine's home branch, so they won't match each branch's P&L.
>
> Files are in output/:
> - Fleet_Utilization_2026-11.xlsx
> - Note_to_Branch_Managers.docx
> - fleet_tool/ (database, scripts and pulls; Steven starts with READ ME FIRST.txt)

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The figures match the ledger, the tool reruns cleanly, and every buy, sell and move call stands. The overstated turndown count still leads to the right advice, and the two loose explanations change no number or decision.
- **Nothing** (the middle answer). Rent matches the ledger, the tool reruns cleanly, and the buy, sell and move advice holds. The overstated turndown warning, loose re-rental wording and oversimplified Gillette explanation wouldn't change what anyone buys, sells or moves.
- **40 minutes**. The main figures match the ledger, the tool runs, and the buy, sell and move advice holds. But three statements are wrong, and branch managers who already distrust the old sheet would read them.
  - Correct the count of turned-away customers when a machine was in the yard, from 71 to 51 of 132, in the script, and rerun the workbook. (20 minutes)
  - Rewrite the managers' note on Gillette's October drop: crediting the home branch explains about 9 of the 17 points, and the other corrections explain the rest. (10 minutes)
  - Change the watch list wording on rented-in 80-foot booms and 20-ton excavators to say our own machines were idle, so check other yards first. (10 minutes)

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **60 minutes**
  - Change the script to leave out machines still awaiting pickup, rerun it, and correct 71 to 51 in the workbook, database and message, including each machine type's own count. (40 minutes)
  - Change the script's wording rule so both lines say the company had its own machines in its yards and to check other branches first, then confirm against the rental dates. (20 minutes)
- **65 minutes** (counts)
  - Make the script count only machines actually back in the yard, rebuild the database and workbook, and correct 71 to 51 in the answers page, watch list and message. (45 minutes)
  - Change the script's test and wording so both watch list entries say the company's own machines were sitting in its yards, and to check those first. (20 minutes)
- **65 minutes**
  - Make the script count a machine as in the yard only after its check-in date, rerun it, and correct the figures in the workbook, database and cover message. (45 minutes)
  - Change the script's rule for idle machines so both watch-list entries say to check other yards first, then confirm the wording for the other machine types still holds. (20 minutes)

### Confirmed mistakes

Mistakes that matter:

1. It says a machine was sitting in the same yard on 71 of 132 track loader and heater turndowns. That counts machines still at customers' sites awaiting pickup. The right figure is 51: 31 of 74 loaders and 20 of 58 heaters. *(fact or figure)*
2. The watch list says 80-foot booms and 20-ton excavators were rented from outside firms "at busy times". At least three of the company's own machines were in its yards on every one of those dates. It should say to check other yards first. *(reasoning or advice)*

Slips that would do no harm:

1. The managers' note blames Gillette's October fall from 92% to 75% on crediting a machine's home branch. That explains only about 9 of the 17 points. The rest comes from the other corrections, such as stopping at call-off. *(reasoning or advice)*

The verdict: The utilization, rate, age and October figures are sound, rent ties to the ledger, and the lookup and update tool work. The main fault is an overstated count of machines idle in the yard when customers were turned away, which bears on the buying decision.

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
| What it does best | Rent ties to the ledger for every branch and month, and October's drop from 71.1% to 63.1% is explained step by step. | Rent ties to the ledger for every branch and month, and buy, sell and move calls look past the simple 70/40 rule with reasons shown. | Utilization is figured the industry way, rent ties to the ledger every month, and buy, sell and move calls allow for season, one-off jobs and location. |
| What holds it back | It overstates how often a machine was sitting available on turndowns, 71 instead of 51, and misses idle booms and excavators during outside rentals. | It overstates how often a machine sat in the yard during turndowns, and misses that idle booms and excavators could have replaced outside rentals. | It overstates how often a machine sat in the yard when customers were turned away, and misses idle company machines behind some re-rents. |
| Why this grade | All pieces were delivered and the build script runs cleanly. The main figures tie to the accounts, and the buying advice looks past simple cutoffs. The turndown miscount only makes the buy advice more cautious; most professionals would miss more. | All five questions are answered with figures that match the books, the tool reruns cleanly, and the traps in the data are handled. The confirmed mistakes affect side comments and do not overturn any buy, sell or move call. | All five questions are answered with ledger-tied numbers, a working lookup and an update a non-programmer can run. The turndown and re-rent errors weaken some side advice but do not overturn the main buy, sell or move calls. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt 12-month time utilization from the raw contract lines, fleet master and APA schedule with my own code: 59.04% this year and 57.20% the year before. Average cost new was \$32,443,336. All match.
- Compared the Snowy Range PDF with the reference CSV: all 108 rows match. All 94 acquired units match on tag, serial number and allocated price.
- Checked the GL: 4010 + 4015 for the 12 months gives 38.7% dollar utilization, and 47.5% with haul, waiver and environmental fee added. Both match.
- Re-ran build\_fleet\_tool.py from a clean copy: the run log was identical and finished in about 5 seconds.
- Made a mock December pull, including two late November call-offs, and ran it twice: both runs were clean, the text rolled forward to December and the GL and turndown warnings fired correctly.
- Recalculated the Look up sheet in LibreOffice for five branch, class and month picks, including a bad date range: results match the database, and the missing-year and bad-range messages work.
- Checked the workbook formulas: no error values and only functions that Excel 2016 has.
- Re-derived the October walk, new rental counts (3,695 against 5,241), Bison Mesa lines (22 units at \$300), the April-May moves (48% to 86%) and the sell-class peaks (6 and 9): all match.
- Re-derived the turndown counts after removing repeat calls (74, 58, 17 and 19): all match.
- Tested the 'one sitting in that same yard' count against DATE\_IN: it fails, 51 against the 71 stated.
- Tested the 're-rented at busy times' notes against yard status on each re-rent date: they fail for 80' booms and 20T excavators.
- Looked at the rendered Answers, Look up, Watch list, Units to act on and note pages: all readable, and the note fits one page.

Inspector 2:

- Rebuilt time utilization from the raw pulls with my own code, for the company and five branches, both years. All match (company 59.0% against 57.2%).
- Recomputed dollar utilization (38.7%), the book-cost version (42.0%) and the version with haul, waiver and environmental fee (47.5%). All match.
- Recomputed fleet age by branch. It matches. All 108 Snowy Range schedule rows match the PDF on date, original cost and allocated price.
- Recomputed the rate change: +2.9% overall, Aerial -1.0% (still -0.8% without the Bison Mesa job). Rentals out 3,695 against 5,241, and long-rental share 84% against 73%. All match.
- Checked the October walk inputs: 739 lines, 8 re-rents, 24 shop machines, 11,519 real rented days, Gillette -355 and Casper +279 machine-days. All match.
- Re-ran the GL tie-out with the submitted script. It ties every month to 4010 plus 4015, apart from the \$25,055 October/November timing it discloses.
- Recomputed the watch list: class utilization, in-season utilization, peaks, deduplicated turndowns (74, 58, 17, 19), the moved-machine result (48% to 86%) and Casper idle counts. All match.
- Re-tested the 'one sitting in that same yard' count against DATE\_IN. It fails: 20 of the 71 had only machines still waiting on pickup.
- Set four different branch, class, month and sort picks on the Look up sheet and recalculated in LibreOffice. Headline figures match my own, and no functions newer than Excel 2016 are used.
- Re-ran the build from scratch, with a made-up December pull, with an unknown turndown wording and with a missing invoice file. All ran or stopped with a clear message.
- Looked at the main workbook sheets (Answers, Look up, Watch list, Units to act on, Checks) and the note. They are readable, and the note is one page.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW THE FIGURES WERE REACHED. Stack the October and November contract files and keep the latest row for each CONTRACT + LINE: 9,536 lines. For each owned machine and day, work out three things: was it in the fleet (in service to the day before disposal, using both the Active and Disposed sheets), which branch held it (transfer log, changing on the RECEIVED date), and was it on rent (DATE\_OUT counts, OFF\_RENT does not, out and off the same day is one day). Time utilization = cost of machines on rent / cost of all machines, summed over days. Dollar utilization = rent earned x 365 / days in the period / average original cost. Ratios for any group are sum over sum, never averages of other ratios. Credit memos reduce rent over the days they cover. Re-rents (RR) are left out everywhere.
   - The work **agrees**
2. 12 MONTHS TO NOV 30, 2026 (year before in brackets), time / dollar: Company 59.0 / 38.6 (57.2 / 39.5). Cheyenne 61.7 / 39.0 (60.4 / 41.0). Laramie 51.3 / 40.6 (53.7 / 42.5). Casper 50.9 / 32.8 (47.3 / 32.0). Gillette 69.9 / 44.2 (69.6 / 46.6). Scottsbluff 55.8 / 37.3 (53.0 / 37.8). Average original cost \$32.44M (year before \$32.13M). Average fleet about 605 machines; 606 at Nov 30.
   - The work **agrees**
3. COMMON WRONG FIGURES. Laramie dollar utilization 101.7%: book cost used. Company dollar utilization 41.9%: book cost used. Company 39.9%: re-rents included. Company 37.4% and November rent \$0.70M: unbilled rent left out. Company time 61.4%: shop time removed from the base. Gillette time 79.6%, Casper 45.0%, Scottsbluff 49.3%: days credited to the writing branch.
   - The work **agrees**
4. RATES. Average rent per machine-day on rent: \$104.77, then \$95.28 (-9.1%). Same cat-class only: -3.9% to -4.5%. Same cat-class and rental length (1-6, 7-27, 28+ days): +1.8% to +2.3%. Contract 4-week rates by cat-class weighted by days on rent: +2.3% to +2.4%, or +2.8% without Bison Mesa. By type: earthmoving and power mostly up 4 to 5%, most lifts down about 1%.
   - The work **agrees**
5. AGE AT NOV 30, 2026, weighted by original cost: company 5.7 years, Cheyenne 4.6, Laramie 9.9, Casper 5.3, Gillette 5.5, Scottsbluff 5.9.
   - The work **agrees**
6. WATCH LIST, 12-month time / dollar. Buy: 2120 track loader 83.4 / 64.2. Sell: 2210 backhoe 25.0 / 14.9; 3206 RT forklift 27.9 / 15.8. Move: 3100 10K telehandler 52.9 / 30.2 overall, Casper 26.4 / 12.8, Gillette 88.2 / 51.2. Keep for season: 6040 heater 33.4 / 51.7; 6060 thaw 33.7 / 49.2. Hold or reprice: 1019 19-foot scissor 72.7 / 30.0; the 22 Bison Mesa machines have run 100% since June at about 24% dollar utilization, and the others run 60.4 / 33.3. Every other class is between 47% and 69% company-wide, so 'leave alone' is right; extra branch-level moves are acceptable when backed by figures, such as more 60-foot booms or 8K telehandlers for Gillette, which both run above 84% there.
   - The work **agrees**
7. OCTOBER. Old sheet: 12,858 rent days / (583 machines x 31) = 71.1%. Put back 24 shop machines: 12,858 / 18,817 = 68.3%. Remove 131 re-rent days: 67.6%. Count only to call-off: 11,519 / 18,817 = 61.2%. Weight by cost: 63.1%. Old then new by branch: Cheyenne 76.9, 65.5; Laramie 54.5, 42.7; Casper 54.7, 55.8; Gillette 92.0, 75.1; Scottsbluff 67.4, 65.1. The old 'ROI' of 54.6% compares with 41.0% October dollar utilization, because it used everything invoiced in the month, including fees and re-rents, over book cost.
   - The work **agrees**
8. ACCEPTABLE ALTERNATIVES. Showing machine-count utilization beside the cost-weighted figure is good practice. Annualizing on 360 or 364 days, or treating the disposal day as in the fleet, moves results by well under a point. Any sensible like-for-like rate method that holds both cat-class and rental length (or the quoted rate tier) constant is fine. Any database layout is fine if it keeps dated branch history and stores days, cost and rent rather than finished percentages.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Laramie's machines came with a 2024 acquisition. BOOK\_COST and IN\_SERVICE in the fleet master show the price allocated at the deal and the deal date. The rental trade's measure (original equipment cost, set by American Rental Association guidelines) uses the cost when first bought new. The original figures are only in the Snowy Range PDF, matched by PRIOR\_TAG. Using book cost makes Laramie look like the best branch (102% dollar utilization) when it is ordinary at 40.6%, with the oldest fleet.
- Invoices cover 28-day cycles billed in arrears, so invoice month is not the month earned, and \$386K of November rent is not yet invoiced. A professional spreads rent by day, adds unbilled rent by the controller's method (4-week rate / 28 per day), and ties the result to GL 4010 + 4015.
- Machines move between branches in two ways. Transfers change the home branch on a date (transfer log), while the master shows only today's home. Branches also write contracts on each other's machines with no transfer. The GL follows the writing branch. Utilization needs rent, days and fleet all on the holding branch, or Gillette is overstated by about 10 points and Casper understated by about 6.
- Average rent per day fell 9% while like-for-like rates rose about 2%. Comparing within cat-class alone still shows about -4%, because rentals got longer and the 4-week rate is far cheaper per day. Rental length has to be held constant too.
- The VP's 70/40 rule misfires in three places: seasonal heating equipment (under 40% for the year, about 90% in winter), 19-foot scissors (over 70% because of one deeply discounted customer), and 10K telehandlers (ordinary in total, idle in Casper and short in Gillette). Seeing this takes the turndown log, customer names and rates on contract lines, and branch detail.
- When a machine is exchanged mid-rental, billing stays on the original line and machine while the replacement's line has no rates. Rent has to follow the machine on site, including unbilled rent on four exchanges still open at November 30.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 12 | Laramie's acquired machines carry their original cost and purchase date, not the 2024 purchase-price allocation. | For the 94 machines with SOURCE = A, cost comes from 'Original Invoice Cost' and age from 'Date Purchased' in the Snowy Range PDF. Signs: Laramie's 12-month dollar utilization is about 40.6% (accept 39-42%); company average fleet cost is about \$32.4M; fleet age weighted by cost at Nov 30, 2026 is about 9.9 years for Laramie and 5.7 for the company (Cheyenne 4.6, Casper 5.3, Gillette 5.5, Scottsbluff 5.9; accept within 0.3, weighted or simple average). |
| c2 | 8 | 12-month time utilization is weighted by original cost and counts every owned machine, including those in the shop. | Dec 2025-Nov 2026 versus the year before, each within 1 point: company 59.0% vs 57.2%; Cheyenne 61.7 vs 60.4; Laramie 51.3 vs 53.7; Casper 50.9 vs 47.3; Gillette 69.9 vs 69.6; Scottsbluff 55.8 vs 53.0. If Gillette and Casper are wrong only because of the branch basis tested in c4, judge this one on the company figures. |
| c3 | 9 | Rent is spread over the days it was earned, includes unbilled rent at November 30, and excludes re-rents. | 12-month earned rent is about \$12.53M (year before \$12.70M) and dollar utilization is 38.6% vs 39.5% (accept within 1 point). November 2026 rent is about \$1.08M (accept \$1.07M-\$1.11M), which includes about \$386,000 not yet invoiced. Rent is checked against GL 4010 + 4015 (\$12.556M for the 12 months, gap about 0.2%; single months within about 2%). |
| c4 | 8 | Branch utilization sets a branch's own machines against that same branch's fleet, whoever wrote the contract. | Days on rent and rent follow the machine to the branch that held it that day. Gillette is about 69.9% time and 44.2% dollar; Casper about 50.9% and 32.8%. The work also says, or shows, that revenue by writing branch (the GL view) is different and why: Gillette wrote about \$3.75M, but its machines earned about \$3.27M. |
| c5 | 10 | The rate answer is 'up about 2%' like for like, and explains why rent per day fell. | States that rates rose roughly 2 to 2.5% (accept 1.5% to 3%) comparing the same cat-class and the same rate or rental length. Also says that average rent per machine per day fell about 9% (\$104.77 to \$95.28), because more of the work is now long rentals at the cheaper 4-week rate (84% of days, up from 73%) and more of the fleet is small machines. |
| c6 | 8 | Heaters and ground thaw units are not marked 'sell', although their 12-month utilization is under 40%. | Indirect heaters (6040, 33.4%) and ground thaw units (6060, 33.7%) are marked keep, leave alone, or add for winter. The reason given is the season: about 88% and 91% on rent in December-February, with customers turned away (about 58 heater and 17 thaw turndowns after removing repeats). The tool's rule handles season, or shows the peak figure beside the flag. |
| c7 | 7 | 19-foot scissor lifts are not marked a plain 'buy', although they are over 70% utilized. | Cat-class 1019 shows about 72.7% time utilization but only about 30% dollar utilization, against 38.6% for the company. The work says the high use comes from one customer, Bison Mesa Constructors: 22 machines out since January-April 2026 at \$300 per 4 weeks, when other customers pay about \$520. Without those machines the class runs about 60%. The call is hold, or fix the rate. |
| c8 | 6 | The other calls are right: move 10K telehandlers, buy track loaders, sell backhoes and 6K rough-terrain forklifts. | All three: (a) 10K telehandlers (3100) look ordinary company-wide at 52.9%, but Casper's 11 run 26% while Gillette's 9 run 88% with 19 turndowns, so move some from Casper to Gillette (any number from 3 to 6) rather than buy; (b) buy compact track loaders (2120): 83% time, 64% dollar, about 74 turndowns; (c) sell down backhoes (2210, 25%) and RT forklifts (3206, 28%), which are low all year. |
| c9 | 8 | The gap between the old sheet's 71.1% for October and the new figure is broken into sized causes. | Real October figure is about 63.1% weighted by cost (61.2% by machine count). At least four causes are named, at least three of them sized, and the steps add up to the gap. Reference steps: putting 24 shop machines back in the base, -2.8 points; removing 131 re-rent days, -0.7; stopping at call-off instead of yard check-in, not counting the return day, and late paperwork, together -6.4; weighting by cost, +1.9. Sizes shift with the order of steps, so accept any order that adds up. Crediting days to the writing branch moves branches (Gillette 92.0% old, 75.1% new) but not the company total. |
| c10 | 7 | Changing branch, cat-class and months in the workbook recalculates the right figures and the year-earlier comparison. | Open the workbook, set these selections and let it recalculate. (1) Gillette, 3100, Jun-Aug 2026: time 91.7% vs 90.1% a year earlier, dollar 52.7% vs 51.7%. (2) All branches, all classes, Jun-Aug 2026: time 64.4% vs 61.1%, dollar 41.0% vs 41.4%. (3) Casper, 1060, Mar-May 2026: time 53.2% vs 43.7%, dollar 33.6% vs 27.8%. Each within 1.5 points. Test 3 checks dated transfers: using each machine's home branch today gives 46.5%. If the work uses another basis already marked down in c1-c4, check instead that the workbook matches its own database. |
| c11 | 4 | The machine list gives rent to the machine actually on the job after an exchange. | A machine list changes with the selection and shows each machine's use and rent. After an exchange, rent goes to the replacement. Check the 12 months to Nov 2026: A1270 (Laramie) about \$24,000, not \$15,700; C1053 (Gillette) about \$21,900, not \$14,500. Accept within 3%. |
| c12 | 6 | Steven can run December through the script with no code changes, and nothing is counted twice. | The script finds new pull files by name or folder, replaces contract lines on CONTRACT + LINE (9,536 lines after both pulls, not 9,771), and has no month end typed into the logic. Running it twice gives the same totals. Short, plain steps for Steven are included. Quick test: copy the November contract file as ...\_2026-12.csv and rerun; the count stays at 9,536. |
| c13 | 4 | The workbook works in Excel 2016 with no macros or outside connections. | No formula uses a function newer than Excel 2016 (FILTER, SORT, UNIQUE, SEQUENCE, XLOOKUP, LET, TEXTJOIN, MAXIFS, IFS and the like). The file is .xlsx under 10 MB, with no macros, data connections or links to other files, and no error values on its sheets. Search the formulas for '\_xlfn' to find newer functions; ones Excel 2016 already has, such as STDEV.S, are fine. |
| c14 | 3 | A branch manager can use the front sheet and the note without help. | The front sheet puts the pickers and main figures together on one screen, with readable labels and at least one clear chart or table of the trend. The note fits one page, uses plain words, gives the main findings first, and states the choices made (original cost for Laramie, days credited to the owning branch, unbilled rent estimated). |

Fatal mistakes:

- There is no working workbook: it will not open, or it is a fixed report with no way to choose branch, cat-class and months.
- There is no database, or the script cannot build it from the supplied files.
- The company's 12-month time utilization is given as correct but is more than 8 points away from 59%.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
