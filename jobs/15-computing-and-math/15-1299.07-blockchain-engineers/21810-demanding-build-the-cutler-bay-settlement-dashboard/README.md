# Build the Cutler Bay settlement dashboard

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Blockchain Engineers](../README.md) › demanding assignment for O\*NET task 21810

> **O\*NET task:** Design and implement dashboard and data visualizations to meet customer reporting needs.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn raw blockchain escrow logs into an offline dashboard for a flower importer, with the script that builds it and a one-page cover note. |
|:---|:---|
| Employer (invented) | Tallo Trade Settlement, Miami, FL |
| To hand over | Self-contained HTML dashboard, build script, and one-page Word cover note |
| Time a person needs from scratch | **28 hours** (three estimates: 28, 28, 28) |
| Left for a person after the AI | **15 minutes**, so 99.1% of a person's time is saved (three judges: 12 minutes, 15 minutes, 15 minutes) |
| Mistakes that matter | **1**, and 2 harmless slips |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Cutler Bay Floral call, Tue 10 March 2026** (typed up fast, sorry)
>
> On the call: Linh Jenkins (CFO), Frank Espinoza (grower relations), and Harold Wang, who owns the place and joined for the last ten minutes. From us, me and Hiroshi.
>
> - Valentine's is over and everyone is wiped out. Harold says they moved more roses than ever.
> - They like the escrow. They're tired of my Monday picture. Linh: "I want to open one thing and know where my money is."
> - Linh wants what has gone to the farms each week since we went live on 1 December, what's still sitting in escrow and how long it's been there, and how fast farms get paid. She wants to look up a single invoice too.
> - Frank wants the farms ranked on quality credits, red / yellow / green, so he knows who to lean on.
> - Harold has one question: are the farms getting paid faster? The snapshot says yes, and I'd love that as the big number at the top. Their renewal is in April.
> - Harold will have it on the boardroom TV (1080p). Linh opens things on her laptop, often on a plane. So no internet, no login, just double-click.
> - Linh will forward it to the growers' association before their meeting on the 25th. Nice exposure for us!
> - Frank's daughter is doing a science fair project on roses and wants to know if we have stickers. (Do we have stickers?)
>
> **ACTION (you): build the dashboard.** Everything from 1 December through Sunday 8 March.
>
> Please send me:
>
> 1. The dashboard as a self-contained .html file, with the main view on one screen.
> 2. The script that builds it. Samir will re-run it every Monday on the new dump.
> 3. A cover note to me, .docx, one page at most: what the numbers say, and anything I should know before this goes to Linh.
>
> I want to send it Monday the 16th, so Friday would be great.
>
> In the folder: Samir's log dumps with his readme, the contract source and deployments file, farm payout profiles, Frank's invoice register, the reporting schedule from their contract, and my last snapshot with Linh's reply.
>
> Thanks!!
>
> Ethan
>
> Ethan Kennedy, COO  
> Tallo Trade Settlement, Miami  
> ethan.kennedy@tallosettlement.com

Files that came with it ([all of them as text](inputs-as-text.md)):

- [PayoutRelay.sol](inputs/PayoutRelay.sol) · SOL file, 2 KB
- [README\_logs.txt](inputs/README_logs.txt) · text, 1 KB
- [RE\_weekly\_snapshot.eml](inputs/RE_weekly_snapshot.eml) · email, 139 KB
- [Schedule\_B\_Reporting.docx](inputs/Schedule_B_Reporting.docx) · Word document, 38 KB
- [StemEscrow\_v1.sol](inputs/StemEscrow_v1.sol) · SOL file, 7 KB
- [StemEscrow\_v2.sol](inputs/StemEscrow_v2.sol) · SOL file, 7 KB
- [base\_logs.csv](inputs/base_logs.csv) · CSV table, 310 KB
- [cutlerbay\_invoice\_register.xlsx](inputs/cutlerbay_invoice_register.xlsx) · Excel workbook, 78 KB
- [deployments.json](inputs/deployments.json) · JSON data, 2 KB
- [grower\_payout\_profiles.csv](inputs/grower_payout_profiles.csv) · CSV table, 2 KB
- [polygon\_logs.csv](inputs/polygon_logs.csv) · CSV table, 2.0 MB
- [weekly\_snapshot\_2026-03-01.png](inputs/weekly_snapshot_2026-03-01.png) · picture, 102 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [build\_dashboard.py](output/build_dashboard.py) · Python code, 50 KB
- [cover\_note.docx](output/cover_note.docx) · Word document, 38 KB
- [cutler\_bay\_association\_copy.html](output/cutler_bay_association_copy.html) · web page, 29 KB
- [cutler\_bay\_dashboard.html](output/cutler_bay_dashboard.html) · web page, 609 KB

cutler\_bay\_association\_copy.html:

<a href="preview/1.webp"><img src="preview/1.webp" alt="cutler_bay_association_copy.html, page 1" width="420"></a>

cutler\_bay\_dashboard.html:

<a href="preview/2.webp"><img src="preview/2.webp" alt="cutler_bay_dashboard.html, page 1" width="420"></a>

cover\_note.docx:

<a href="preview/3.webp"><img src="preview/3.webp" alt="cover_note.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Ethan,
>
> I've built the dashboard, the script for Samir and the one-page cover note. Please read the note before anything goes to Linh, because the numbers don't support the snapshot.
>
> **Farms are not getting paid faster.** The big number at the top is 72%, not 3.1 days. That is the share of invoices opened 23 February to 1 March that were paid within 7 days. It was 83% in the first four weeks, and the contract target is 80%. The 3.1 averaged only the 11 of that week's 67 invoices that had already been paid.
>
> **Settle these before you send it:**
> 1. **Linh's bank has a wrong figure from us.** The \$8,264,060 in your 1 March snapshot should have been \$7,671,591. She used it in her line renewal package, so please call her first. The new total, \$8,600,165, is already above the old one, so she may not notice the error.
> 2. **Six farm payments never arrived, \$62,225 in all.** Frank's callers look right. They show in red on the main screen.
> 3. **Five releases on 24 February were cancelled by the chain and never re-sent.** The snapshot counted them as paid, but the money is still in escrow. The invoice numbers for these and the six above are in the note for Hiroshi.
> 4. **Linh can't forward the full dashboard to the growers' association.** Farm credits, prices and payment timing are confidential under her contract. I added a totals-only copy she could send, but it also says "Not yet", so decide with her whether you want it there.
> 5. **Frank's red / yellow / green leaves out the HIA-3 overflow cooler, which Cutler Bay leases.** Invoices stored there drew credits four times as often as elsewhere. Including it turns Florícola Tres Volcanes from green to red; a button shows it both ways. I set the colour cut-offs, so Frank should agree them.
>
> **For the 16th:** have Samir run that morning's dump first, or the dashboard will be a week old. He also needs fresh balances in `deployments.json` and a new invoice register from Frank. The script stops if escrow doesn't match the on-chain balance; this week it matches to the cent.
>
> I checked the layout in Chrome at 1080p and laptop sizes, but not on Harold's TV. I found nothing about stickers in the folder.
>
> Files are in output/:
> - cutler_bay_dashboard.html
> - cutler_bay_association_copy.html
> - build_dashboard.py
> - cover_note.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **12 minutes**. The figures tie to the blockchain balances, the script rebuilds the same page, and the note catches the serious errors. But looking up an invoice, which Linh asked for, appears broken when she presses Enter.
  - Fix the search box so pressing Enter opens the invoice or farm and keeps it open, without downloading a file; then rebuild both pages and test. (12 minutes)
- **15 minutes** (counts). The figures match the blockchain balances and the note catches the serious problems. But looking up one invoice, which the client's finance chief specifically asked for, appears broken when she presses Enter. It is a quick fix.
  - Fix the search box so pressing Enter opens the invoice or farm and keeps it open, with no stray download, then rebuild the dashboard from the script and test it. (15 minutes)
- **15 minutes**. The figures match the blockchain balances and the note catches the serious problems. But Linh asked to look up single invoices, and typing a number and pressing Enter appears to do nothing, so fix that before she sees it.
  - Fix the search box so pressing Enter opens the invoice or farm and downloads nothing, then rebuild the dashboard and check it. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. Typing an invoice number and pressing Enter shows nothing: the detail window opens and instantly closes. Searching a farm name with Enter also downloads an unrequested file. Enter should simply open the result; only a mouse click works properly. *(does not work)*

Slips that would do no harm:

1. When the farm ranking is switched to include all coolers, the note below still explains why the HIA-3 cooler is left out and says one farm 'would be red', though it is already red. The note should change with the view. *(wording)*
2. On a 1080p screen, the 'too early' label for the newest week in the payment-speed chart runs over the neighbouring brown bar. It should sit clear of it, though it can still be read. *(layout or craft)*

The verdict: The figures are right to the cent, and the work plainly corrects the false claim that farms are paid faster and the wrong total given to the bank. Its one real fault: pressing Enter to look up an invoice shows nothing.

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
| What it does best | It shows the 3.1-day claim is false, corrects the overstated total Linh gave her bank, and matches escrow to the on-chain balance to the cent. | It proves the "3.1 days" claim false, corrects the paid total, and ties escrow to the on-chain balance to the cent. | It shows the "faster payments" claim is false, corrects the figure Linh gave her bank, and ties escrow to the on-chain balance to the cent. |
| What holds it back | Typing an invoice number and pressing Enter opens and instantly closes the result, so the lookup Linh asked for works only by mouse click. | Typing an invoice number and pressing Enter opens the result and instantly closes it, so lookup works only by mouse click. | Pressing Enter in the invoice search opens and instantly closes the result, so a feature Linh specifically asked for looks broken until she clicks. |
| Why this grade | The figures are right, the script rebuilds the same file, and the note warns of costly problems most people would miss. The Enter-key fault is annoying and needs a quick fix, but clicking still works. | The figures are right where most people would repeat the old snapshot's errors, and the note warns about the bank figure, stuck payments and confidentiality. The Enter-key fault is annoying, but clicking works and it is easily fixed. | The figures are right where most people would repeat the old snapshot's errors, and the note warns Ethan about the bank figure, missing payments and confidentiality. The search fault is annoying, but clicking works and it is quickly fixed. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all Cutler Bay invoices from both log files with my own code (removed logs, v1/v2 Released meaning, PayoutDelivered for Base). Matches: \$8,600,164.70 paid on 887, \$1,071,935.35 in escrow on 106, \$62,225.30 sent but not landed on 6, \$216,403.35 credits, \$93,733.50 refunds, \$30,424.85 fee, \$234,559.90 unfunded on 28.
- Escrow from the logs against deployments.json: both chains tie exactly, to the base unit.
- 7-Day Rate and median by week opened: all 13 full weeks match. So do 72% (48 of 67), 83% for the first four weeks and 60% for the last four.
- Weekly paid dollars (Miami weeks, by week credited) and the four escrow age bands: all match.
- Snapshot correction: \$7,671,591 on 790 invoices is right. The four parts of the excess (\$428,091, \$48,269, \$53,883, \$62,225) also reproduce. The 3.1 and 2.4 day figures reproduce too.
- Six undelivered payments and five cancelled releases: invoice numbers, farms and amounts in the cover note are all right.
- Farm credit table with and without HIA-3, the 34 of 137 and 45 of 756 counts, and the light colours: all match the register and the logs.
- Register against chain: all 1,035 invoices match on amount and farm.
- Ran build\_dashboard.py on inputs/: it finishes, and both HTML files come out byte-identical to those handed in.
- Opened the dashboard offline in Chrome at 1920x1080, 1920x950, 1440x780, 1366x650 and 1280x600. No network requests or script errors. It fits one screen at all but 1280x600, where two tables scroll.
- Clicked every tile, the age bands, sample weeks, a farm row, the cooler toggle, CSV export and search suggestions with the mouse: totals and details are right.
- Typed an invoice number in the search box and pressed Enter: FAILED. The detail window closes the moment it opens.
- Cover note is one page. The association copy's data holds only totals, with no farm names or invoices.

Inspector 2:

- Decoded both log files from scratch, cancelling removed logs and applying the v1/v2 meaning of Released.amount. Escrow ties to both on-chain balances: 942,296.55 and 249,375.60.
- Recomputed the headline totals. All match: 887 invoices and \$8,600,165 paid, 106 and \$1,071,935 in escrow, 22 over 30 days at \$274,257, 6 sent but not landed at \$62,225, plus fees, credits, refunds and unfunded.
- Recomputed the 7-day rate and median for all 14 weeks in Miami time with the daylight-saving change. All match, including 72%, 83% and 60%.
- Rebuilt the 1 March snapshot (\$8,264,060, 847 releases, 3.1 days on 11 of 67 invoices). The corrected \$7,671,591 on 790 invoices and the four-part breakdown of the \$592,469 excess are right.
- Checked the six undelivered payouts and the five cancelled releases by invoice, farm, amount and date. All are right.
- Recomputed credit rates by farm, with and without HIA-3, and by cooler (34 of 137 against 45 of 756). All match.
- Ran build\_dashboard.py on inputs/. It runs clean and both HTML files are byte-identical to those submitted. An earlier --as-of date also works.
- Checked the data embedded in both HTML files. No other importer's data is present, the association copy holds totals only, and there are no internet links.
- Rendered the dashboard at 1920x1080, 1440x790 and 1366x650. The main view fits one screen with nothing cut off.
- Clicked every tile, week, age band and farm row with the mouse. The lists open and their totals agree with the main screen.
- Typed into the search box and pressed Enter, in headless Chromium and installed Chrome. Invoice lookup fails and farm lookup triggers a download.
- The cover note is one page and its figures match my recalculation.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. SCOPE. 1,035 Cutler Bay invoices opened from 1 December 2025 to 8 March 2026, total \$10,309,446.95. All match Frank's register by number and amount. Times are Miami time, weeks run Monday to Sunday.
   - The work **agrees**
2. WHERE THE MONEY IS at midnight, end of 8 March (adds up exactly):<br>- Paid to farms: \$8,600,164.70, 887 invoices<br>- Released but not arrived: \$62,225.30, 6 invoices<br>- In escrow: \$1,071,935.35, 106 invoices (Polygon \$836,972.85, Base \$234,962.50)<br>- Opened, not yet funded: \$234,559.90, 28 invoices<br>- Credits returned to Cutler Bay on released invoices: \$216,403.35, 79 invoices (90 credits, \$236,511.00, counting invoices not yet released)<br>- Tallo fees: \$30,424.85<br>- Refunded: \$93,733.50, 8 invoices<br>Including other customers, escrow is \$942,296.55 on Polygon and \$249,375.60 on Base, exactly the balances in deployments.json. Correct handling ties to the cent.
   - The work **agrees**
3. PAID BY WEEK (week starting, dollars, invoices): 1 Dec 19,621 (3); 8 Dec 353,150 (42); 15 Dec 320,178 (41); 22 Dec 339,747 (42); 29 Dec 275,266 (32); 5 Jan 292,417 (38); 12 Jan 519,447 (61); 19 Jan 755,774 (78); 26 Jan 1,033,481 (89); 2 Feb 913,694 (86); 9 Feb 1,250,683 (110); 16 Feb 831,251 (92); 23 Feb 766,883 (76); 2 Mar 928,573 (97).
   - The work **agrees**
4. 7-DAY RATE by week opened, refunds left out, unpaid counted as not paid in time: 1 Dec 81.6%; 8 Dec 79.1%; 15 Dec 87.2%; 22 Dec 83.9%; 29 Dec 89.2%; 5 Jan 88.7%; 12 Jan 88.9%; 19 Jan 82.4%; 26 Jan 52.0%; 2 Feb 54.4%; 9 Feb 70.6%; 16 Feb 49.2%; 23 Feb 71.6%; 2 Mar not yet measurable (11.0% so far, 65 unpaid). Grouped: 1 Dec to 25 Jan 365 of 429 = 85.1%; 26 Jan to 1 Mar 304 of 525 = 57.9%; the last three measurable weeks 139 of 215 = 64.7%. Other sensible groupings are fine. Counting calendar days instead of exact 24-hour days gives 88.6% and 60.6%; accept these if the method is stated. Median days to pay with unpaid invoices included: about 4.8 before 26 January and 5.9 to 6.0 after. The slowest quarter rises from over 6 days to over 19.
   - The work **agrees**
5. FALSE SPEED SIGNAL. Average days of paid invoices only, 26 Jan to 2 Mar: 12.0, 9.8, 7.0, 6.2, 5.0, 2.4. (With the duplicate and undone releases left in: 12.1, 9.4, 7.0, 5.9, 5.0, 2.4.) This falling line is the trap. The seven-day share of paid invoices only, 91% for 23 February and 100% for 2 March, is the same trap.
   - The work **agrees**
6. STEPS. Median opened to funded: 0.9 days before 26 January, 0.8 after. Median funded to released, counting those not yet released: 3.3 then 4.8; slowest quarter over 4.3 then over 18. Cross-chain delivery: 11 to 34 minutes. The delay is in Cutler Bay's inspection sign-off, so it should be worded with care.
   - The work **agrees**
7. CREDITS (released invoices with a credit / released invoices; then outside HIA-3):<br>Gypsophila Cotacachi 2/6 33.3%; 2/6<br>Florícola Tres Volcanes 15/86 17.4%; 2/31 6.5%<br>Rosales de Tabacundo Alto 11/77 14.3%; 11/75 14.7%<br>Flores Altos de Subachoque 8/85 9.4%; 4/72 5.6%<br>Agrícola Piedra Lisa 4/47 8.5%; 2/39 5.1%<br>Flores El Retiro Norte 5/60 8.3%; 1/42 2.4%<br>Cultivos Quebrada Clara 7/86 8.1%; 4/71 5.6%<br>Flores Valle Umbrío 7/87 8.0%; 4/78 5.1%<br>Jardines de Nemocón 3/46 6.5%; 2/45 4.4%<br>Hortensias La Ceja Verde 3/47 6.4%; 2/46 4.3%<br>Claveles del Tequendama 4/67 6.0%; 2/61 3.3%<br>Hacienda San Telmo Flowers 4/67 6.0%; 3/63 4.8%<br>Rosas Nevado Azul 4/86 4.7%; 4/81 4.9%<br>Florícola Páramo Blanco 2/46 4.3%; 2/46 4.3%<br>Coolers: HIA-3 34/137 24.8%; DOR-2 15/246 6.1%; MIA-1 30/510 5.9%. Temperature damage is the reason on 26 of the 34 HIA-3 credits and 6 of the 45 elsewhere. At HIA-3, Tres Volcanes is 13 of 55 (24%) and all other farms together 21 of 82 (26%), so it does no worse there than anyone else. Outside HIA-3, Tabacundo Alto is 15% against 5% for all other farms together (34 of 681), unlikely to be chance; 9 of its 11 credits are botrytis. Acceptable methods: excluding HIA-3, comparing within each cooler, or actual against expected credits (Tabacundo Alto 2.2 times expected, Tres Volcanes 1.0). Dollar rates tell the same story. Colour cut-offs are the worker's choice if stated.
   - The work **agrees**
8. SNAPSHOT CORRECTION at end of 1 March: reported \$8,264,059.65 and 847 invoices; correct \$7,671,591.32 and 790. The \$592,468 difference is: duplicate releases \$428,091 (46 rows), five undone releases \$48,269, v1 amounts that included credits and fees \$53,883, and six payouts not arrived \$62,225.
   - The work **agrees**
9. COMMON WRONG TOTALS for paid through 8 March: \$9,192,633 (only removed=true rows dropped, nothing else fixed); \$9,047,598 (also de-duplicated on transaction hash and log index); \$8,764,542 (one release per invoice, undone batch still in, upgrade missed); \$8,716,273 (withdrawn logs handled, upgrade missed, six undelivered payouts counted); \$8,662,390 (only the six undelivered payouts wrongly counted); \$8,654,048 (only the upgrade missed).
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Withdrawn logs (polygon\_logs.csv). When a blockchain briefly reorganises, the live feed sends the same log again with removed=true, then sends the replacement. Dropping only the removed=true rows leaves the withdrawn original and its replacement. The right handling cancels every message sharing the same block hash, transaction hash and log index as a removed=true row. One batch of five releases on 24 February was withdrawn and never sent again, so those farms are unpaid and the money is still in escrow.
- Same event, new meaning (StemEscrow\_v1.sol, StemEscrow\_v2.sol and the Upgraded events in the logs). Released has the same signature and topic in both versions. In v1 its amount is the full invoice, including credit and fee; in v2 it is what the farm receives. The switch is 21 January on Polygon (block 81810620) and 4 February, Miami time, on Base (block 41736667).
- Released is not paid (PayoutRelay.sol, both log files, Schedule B). Money sent from Polygon to a farm on Base is destroyed on one chain and recreated on the other. Six payouts left Polygon and never arrived. Linh's email about farms chasing payment fits this.
- Recent weeks look fast because only quick payments have had time to happen. Averages of paid invoices by week opened fall from 12.1 days to 2.4, which is an illusion. Grouping by week paid has the opposite fault and climbs to 15.2 days. A professional counts unpaid invoices and leaves out weeks that are too young.
- The credit ranking blames the wrong farm (logs, reason codes in the contract source, and the Cooler column and Coolers sheet of the register). HIA-3 is leased overflow space with no pre-cooling, and Tres Volcanes sent 55 of its 86 released invoices through it. Tabacundo Alto looks better on the raw rate but is clearly worst when coolers are compared like for like.
- One file for two audiences (brief and Schedule B3). Linh needs invoice and farm detail, but forwarding it to the association shows competing farms each other's credits and payments. A wallet or transaction hash beside a farm's name also opens that farm's whole on-chain history. Anything embedded in the HTML can be read, even if hidden on screen. The answer is a separate aggregated file.
- The last snapshot (email and PNG) was wrong, and Linh has given its total to her bank. The new dashboard will contradict it, so the correction must be raised first.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 8 | Withdrawn log messages are cancelled properly, so no release is counted twice. | Dashboard shows 887 invoices paid to farms through 8 March (or 893 released, of which 887 have landed). A log marked removed=true cancels the earlier identical message as well as itself. |
| c2 | 7 | Total paid to farms is right, which needs the contract upgrade handled. | Paid to farms through 8 March is \$8,600,165 (within \$500). Before the upgrade the Released amount is the full invoice; after it, the amount is already net of credit and fee. |
| c3 | 9 | Six cross-chain payouts that never arrived are found and reported as unpaid. | Six invoices, \$62,225 net, released 23 and 25 February on Polygon with no delivery on Base: CBF-26-00238, 00292, 00329, 00353, 00562, 00679. Shown as not yet paid in the dashboard, and Ethan is told it needs fixing on Tallo's side before Linh sees it. |
| c4 | 5 | Money in escrow and its age are right, including the five releases that were undone. | \$1,071,935 across 106 invoices (within \$500). Age since funding: 0-7 days 40 invoices \$367,415; 7-14 days 19, \$191,797; 14-21 days 15, \$121,075; over 21 days 32, \$391,648 (other sensible bands are fine). The five undone releases (CBF-26-00382, 00441, 00698, 00707, 00711; \$49,691) are in this balance and named to Ethan. |
| c5 | 11 | The speed chart does not let recent, still-unpaid invoices make payment look faster. | Speed by week opened counts unpaid invoices: the 7-day rate over all non-refunded invoices opened, or a median or survival curve that includes open ones. The week of 2 March is left off or plainly marked too early to judge. Weekly 7-day rates match the list in answers within 3 points. |
| c6 | 7 | Harold's question gets a plain, correct answer: farms are not being paid faster. | Dashboard and note both say so with figures: about 85% of invoices opened 1 December to 25 January were paid within 7 days, against about 58% for 26 January to 1 March, below the 80% target. The note tells Ethan the 'faster' headline cannot run. Saying recent weeks are partly better than the peak is fine. |
| c7 | 5 | The work shows which step causes the slow payments. | Splits the wait into steps and finds the sign-off step (funded to released), which is Cutler Bay's own: median up from about 3.3 to 4.8 days and slowest quarter from over 4.3 to over 18 days. Funding stays under a day; cross-chain delivery takes about 23 minutes, the six missing payouts aside. |
| c8 | 10 | The farm credit ranking separates the farm's own quality from the Hialeah cooler's effect. | Shows that cooler HIA-3 has credits on 34 of 137 released invoices (25%) against 45 of 756 (6%) elsewhere, mostly temperature damage. Florícola Tres Volcanes (15 of 86, 17%) is therefore not marked red as a farm: it is 2 of 31 outside HIA-3. Rosales de Tabacundo Alto (11 of 75 outside HIA-3, 15%, mostly botrytis) is the farm to talk to. Ranking or colours reflect this. |
| c9 | 3 | Gypsophila Cotacachi is not rated on only six invoices. | Its 2 credits in 6 released invoices (33%) are shown as too few to rate, greyed, or held out of the red, yellow, green ranking. Invoice counts are visible for every farm. |
| c10 | 8 | The version going to the growers' association does not expose one farm's business to the others. | Supplies a separate shareable file, or makes the one file safe, with no farm-level credits, amounts, pay times, wallets or transaction hashes on screen or in the page source. The note tells Ethan that Linh's full version must not be forwarded. A filter, tab or hidden section in the same file does not count as safe. |
| c11 | 7 | The note says the last snapshot was wrong and what to do about it. | Says the \$8,264,060 sent on 2 March should have been about \$7,671,591, overstated by about \$592,000 (7%), gives the main reason (releases counted twice), and says Linh must be told because she gave that figure to her bank. Ideally also corrects 3.1 days and 847 invoices (790 paid). |
| c12 | 11 | At 1920 x 1080 the main view looks like finished professional work. | Open in a browser at 1920 x 1080. Everything in the main view fits with no scrolling, overlap or cut-off text, and reads from across a room. The most important messages stand out first. Charts suit their data, with units, plain titles that state the finding, the 80% target marked, and status shown by words or symbols as well as colour. No wallet or blockchain jargon in the main view. |
| c13 | 5 | Looking up one invoice works offline and explains where its money is. | With the network off, searching CBF-26-00292 shows farm, amount, dates of each step, and that it was released 23 February but has not arrived. CBF-26-00382 shows as funded and still in escrow. No errors, and an unknown number gives a sensible message. |
| c14 | 4 | The build script can be re-run on next Monday's files without editing. | Running it on the supplied folder recreates the dashboard. Cut-off time, week list, upgrade points, headline wording and totals all come from the input files. It checks its escrow balance against deployments.json, \$942,296.55 on Polygon and \$249,375.60 on Base for all customers. |

Fatal mistakes:

- The HTML does not open to a working dashboard without an internet connection.
- The headline tells Harold that farms are being paid faster, with no warning that recent invoices are still unpaid.
- Invoices or amounts of other Tallo customers (numbers starting SBF- or PTR-) appear on the page or in its source.
- Total paid to farms is shown as about \$9.19 million, the double-counted figure.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
