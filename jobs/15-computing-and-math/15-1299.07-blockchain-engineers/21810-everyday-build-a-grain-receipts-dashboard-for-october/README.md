# Build a grain receipts dashboard for October

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Blockchain Engineers](../README.md) › everyday assignment for O\*NET task 21810

> **O\*NET task:** Design and implement dashboard and data visualizations to meet customer reporting needs.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn a permissioned ledger's event export into a single-file interactive dashboard of a grain cooperative's warehouse receipts, with a script that rebuilds it each month. |
|:---|:---|
| Employer (invented) | Millrace Ledger, Minneapolis, MN |
| To hand over | Interactive HTML dashboard and the script that builds it |
| Time a person needs from scratch | **18 hours** (three estimates: 18, 18, 20) |
| Left for a person after the AI | **15 minutes**, so 98.6% of a person's time is saved (three judges: 15 minutes, 15 minutes, 15 minutes) |
| Mistakes that matter | **2**, and 1 harmless slip |
| The AI worked for | 10 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Lauren Jimenez <lauren@millraceledger.com>  
> **To:** Emeka Abebe <emeka@millraceledger.com>  
> **Cc:** Daniel Ryan; Dennis Mensah  
> **Date:** Thursday, November 5, 2026, 8:52 AM  
> **Subject:** Fwd: receipts dashboard!
>
> Hi Emeka,
>
> Here it is, finally! Debra's note is below and her wish list is attached. It's all very doable I think, but you're the judge of that.
>
> What I'd love back is the finished October dashboard for Chippewa Bend as one HTML file I can just email her, everything inside it, plus the script that builds it. Dennis will run it at the end of November on a fresh export, so please make it easy for him to swap in new files. Any language he already has on the box is fine (Daniel's notes say what's there).
>
> Daniel pulled the event export yesterday, and his notes explain it. The reference workbook has locations, address book and bids. Oh, and last month's PDF is in there too, so you can see what she gets now, and the numbers should carry on from it. Our logo too, small please, it's their page!
>
> I'm walking Debra through it Tuesday the 10th at 10, so Monday end of day would be perfect.
>
> Thank you!!  
> Lauren
>
> ---------- Forwarded message ----------  
> **From:** Debra Andrews, Chippewa Bend Grain Cooperative  
> **Date:** Tuesday, November 3, 2026, 2:14 PM  
> **Subject:** receipts dashboard!
>
> Lauren,
>
> Sorry this took me so long, harvest. The wish list is attached. The PDF has been fine, but every month I end up retyping it into something for the board and something else for Janet at the bank, and then Peggy asks me about one elevator and I have to go digging. One page we can all open would save me a day.
>
> October is the one I need first. It was a big month and the board meets on the 17th.
>
> Thank you, and say hi to everybody.
>
> Debra

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Chippewa\_Bend\_Receipts\_2026-09.pdf](inputs/Chippewa_Bend_Receipts_2026-09.pdf) · PDF, 4 KB
- [GrainReceipt.abi.json](inputs/GrainReceipt.abi.json) · JSON data, 4 KB
- [Receipts\_dashboard\_wish\_list.docx](inputs/Receipts_dashboard_wish_list.docx) · Word document, 37 KB
- [chippewa\_bend\_reference.xlsx](inputs/chippewa_bend_reference.xlsx) · Excel workbook, 12 KB
- [contract\_state\_2026-10-31.json](inputs/contract_state_2026-10-31.json) · JSON data, 1 KB
- [event\_export\_notes.md](inputs/event_export_notes.md) · text, 2 KB
- [millrace\_logo.svg](inputs/millrace_logo.svg) · drawing (SVG), 1 KB
- [receipt\_events\_chippewa\_bend.csv](inputs/receipt_events_chippewa_bend.csv) · CSV table, 977 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Chippewa\_Bend\_Receipts\_2026-10.html](output/Chippewa_Bend_Receipts_2026-10.html) · web page, 45 KB
- [dashboard\_build/build\_dashboard.py](output/dashboard_build/build_dashboard.py) · Python code, 20 KB
- [dashboard\_build/dashboard\_template.html](output/dashboard_build/dashboard_template.html) · web page, 25 KB
- [dashboard\_build/millrace\_logo.svg](output/dashboard_build/millrace_logo.svg) · drawing (SVG), 1 KB
- [dashboard\_build/README.md](output/dashboard_build/README.md) · text, 3 KB

Chippewa\_Bend\_Receipts\_2026-10.html:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Chippewa_Bend_Receipts_2026-10.html, page 1" width="300"></a>

dashboard\_build/dashboard\_template.html:

<a href="preview/2.webp"><img src="preview/2.webp" alt="dashboard_build/dashboard_template.html, page 1" width="420"></a>

dashboard\_build/millrace\_logo.svg:

<a href="preview/3.webp"><img src="preview/3.webp" alt="dashboard_build/millrace_logo.svg, page 1" width="420"></a>

Covering note. The graders had it too.

> Lauren,
>
> The October dashboard is ready to email to Debra, and the script for Dennis is with it. All seven items on her wish list are in, plus the location and commodity picker. It opens by double-clicking and needs no internet.
>
> | | Oct 31 | Change from Sep 30 |
> |---|---|---|
> | Open receipts | 245 | +94 |
> | Bushels outstanding | 5,942,283.11 | +2,503,316.25 |
> | Bushels pledged | 4,367,863.06 (73.5%) | +2,044,962.00 (+6.0 points) |
> | Bushels not pledged | 1,574,420.05 | +458,354.25 |
> | Pledged to Prairie Lakes | 4,146,668.73, worth \$22,241,080.23 | |
>
> **Checks**
> - October matches the contract's own totals exactly.
> - It opens at last month's PDF closing figure. Rebuilding September reproduces that PDF's monthly activity and pledged totals.
> - I recalculated all 35 location and commodity combinations separately, and they agree.
> - Items 1 to 6 print on two letter pages and read clearly in black and white. I tested in Chrome but not in Edge.
>
> **Before Tuesday**
> - **Maynard:** it shows 82.6% of capacity because the approved 150,000 bu ground pile is counted, as Debra asked. Against the permanent license alone it would be 103.6%. The pile is approved for corn only, through March 31, and the page says so. The board may ask.
> - **What Janet will see:** there are no member names or ledger addresses anywhere in the file. She will see which member numbers have grain pledged to Kandi Valley and CCC, because the wish list asks for the lender on every receipt. Please check that Debra is comfortable with that before it goes to the bank.
> - **Over 365 days:** seven receipts, listed by number. Five are the co-op's own.
>
> **For Dennis**
> - For November he needs a fresh export, the contract totals for November 30, and a November 30 bids sheet in the workbook. Then he runs one command; the README has the steps.
> - The script stops and says why if the totals don't match, the bids are missing, or a holder isn't in the address book. I tested it with a made-up November.
> - Daniel will need to supply the contract totals file each month, since the script won't build without it.
>
> Please send Debra only the HTML file. The workbook has member names in it.
>
> Files are in output/:
> - Chippewa_Bend_Receipts_2026-10.html
> - dashboard_build/
>   - build_dashboard.py
>   - dashboard_template.html
>   - millrace_logo.svg
>   - README.md

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 15 minutes | 2 | 1 |
| Without it | 15 minutes | 1 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **15 minutes**. The figures match the ledger, the filters and two-page print work, and the script rebuilds the page exactly. But searching by grade, which the page invites, shows wrong receipts and a wrong bushel total.
  - Fix the receipt list search so typing a grade such as "US 1 YC" finds only that grade, then rebuild the October page and check it. (15 minutes)
- **15 minutes** (counts). The figures match the ledger and last month's report, and it prints on two pages. But searching by grade, which the page invites, shows the wrong receipts and a badly wrong bushel total.
  - Fix the receipt search so typing a grade such as "US 1 YC" finds only that grade, then rebuild the October page and check it. (15 minutes)
- **15 minutes**. The figures match the ledger and last month's report, and it prints on two pages. But the customer asked to search receipts, and searching by grade, which the box suggests, returns wrong receipts and a wrong bushel total.
  - Fix the receipt search so typing a grade such as "US 1 YC" finds only that grade, then rebuild the October page and try a few searches. (15 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. Searching the receipt list by grade, which the search box invites, gives wrong results. "US 1 YC" shows 98 receipts and 3,655,244.95 bushels, every corn receipt; only 7 receipts, 75,136.32 bushels, have that grade. *(does not work)*

The verdict: The dashboard's October figures are right, match the ledger and carry on from September; it filters, prints on two pages and rebuilds from its script. The one fault is the receipt search, which returns wrong receipts and totals when searched by grade.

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
| What it does best | Every headline figure ties to the blockchain contract and last month's PDF, and the build script stops rather than publish numbers that do not match. | October figures match the contract totals, carry on from September's PDF, and rebuild with one command that stops when inputs are wrong. | Every wish-list item is there, totals match the contract and September's PDF, and the monthly script refuses to publish if the replay disagrees. |
| What holds it back | Searching the receipt list by full grade, such as "US 1 YC", returns every corn receipt with a wrong total, though the search box suggests grade searches. | Searching the receipt list by full grade, such as "US 1 YC", returns every corn receipt and a misleading bushel total. | Searching the receipt list by a full grade such as "US 1 YC" returns every corn receipt and a wrong bushel total. |
| Why this grade | All seven requested sections are there, correct and filterable. It prints on two readable black-and-white pages, hides member names and reruns easily next month. The grade search fault is real but confined to one lookup. | Every section asked for is there and correct, it prints on two readable pages, and next month's run is well guarded. The grade search misleads, but the wrong rows are visible and sorting by grade works. | The dashboard's main figures are right, filters drive the whole page, and it prints on two readable black-and-white pages. Next month's run is simple and guarded. The faulty grade search is real, but narrow and quickly fixed. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **15 minutes**. The figures match the ledger, last month's report carries forward, and it prints on two pages. But searching by grade, which Debra asked for, shows many wrong receipts and a wrong bushel total without any warning.
  - Make the receipt search match the whole grade or date typed, so the list and bushel total are right, then rebuild the October page and test it. (15 minutes)
- **15 minutes** (counts). The month's figures match the ledger, and the page prints properly. But searching by grade, which the search box invites, lists far too many receipts with a wrong bushel total, and the customer and her bank could rely on it.
  - Fix the receipt list search so a typed grade or date finds only matching receipts, then rebuild the October page and check the counts and bushel totals. (15 minutes)
- **15 minutes**. The figures match the ledger and everything requested is there. But searching the receipt list by grade or date gives wrong receipts and a wrong bushel total, which the customer could rely on. The other faults can stay.
  - Make the receipt search match a whole grade or date as typed, so "US 1 Y" finds 59 receipts, not 202; then rebuild the October page and check it. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. Searching the receipt list for a grade or date as displayed returns wrong receipts. "US 1 Y" shows 202 receipts when only 59 have that grade, and the bushel total beside it is wrong too. It should match the whole phrase. *(does not work)*
2. If the monthly export has missing rows, the script often crashes with a raw programming error. The instructions promise a plain "STOPPED" message telling Dennis to pull the export again. No wrong page is produced, but he gets no explanation. *(does not work)*

Slips that would do no harm:

1. The small Millrace logo in the footer has lost its lettering colours. "Millrace" should be navy and "LEDGER" gold, but a style meant for the charts turns both near-black. *(layout or craft)*

The verdict: The October dashboard's figures are right, match the ledger and last month's report, and print cleanly on two pages. However, searching the receipt list by grade or date gives wrong results, and the script can crash without explanation on an incomplete export.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | October figures match the ledger's own totals and carry on from last month's PDF, on a clear page that prints on two sheets. | October figures match the contract's own totals exactly, open at September's closing balance, and print cleanly on two black-and-white pages. | October figures match the ledger's own totals and last month's PDF, and the page covers every wish-list item and prints on two black-and-white-readable pages. |
| What holds it back | Searching for a full grade such as "US 1 Y" returns wrong receipts, and an incomplete export often crashes the script without a plain explanation. | Searching the receipt list for a grade such as "US 1 Y" returns far too many receipts and a wrong bushel total. | Searching the receipt list for a grade such as "US 1 Y" returns many wrong receipts and a wrong bushel total beside them. |
| Why this grade | Every wish-list item is there, the numbers are right, and the bank-privacy and Maynard capacity issues are flagged. The search fault and unexplained crash need fixing, but neither puts a wrong figure in the main report. | Everything on the wish list is there, the numbers are right, and the covering note raises the capacity and privacy questions early. The loose search and occasional unexplained script crash are real but fixable, and no reported figure is wrong. | The numbers are right, everything asked for is there, and next month's run is guarded against bad data. The search flaw and occasional unexplained crash are real but fixable, and neither corrupts the reported figures. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Independent replay of the event CSV (84 duplicate rows dropped, Central month-end): 245 receipts and 5,942,283.11 bu. This matches the contract state, the page and the message.
- All 245 receipt lines (number, location, commodity, grade, bushels, holder, date, age, lender, value) compared with my own replay: no differences.
- September opening balances and pledged totals match last month's PDF (151 receipts, 3,438,966.86 bu, 2,322,901.06 pledged). A September rebuild reproduces the PDF's activity totals.
- Pledged value by lender recalculated from the October 30 bids: it agrees, allowing for per-receipt cent rounding.
- Capacity checked: Granite Falls uses the 1,650,000 bu line, Maynard is 590,000 + 150,000, and 82.6% and 103.6% are both right.
- Re-ran build\_dashboard.py for October: output is byte-identical to the submitted HTML.
- Made-up November run with new bids and state files: builds and prints on 2 pages. A missing bids sheet stops with a clear message.
- All 35 location and commodity filter combinations exercised in Chrome: cards, tables and list agree, each prints on 2 letter pages, no script errors, no network requests.
- Greyscale print of both pages viewed: readable and the fills can be told apart.
- Searched the file for member names and ledger addresses: none found.
- Sorting on all nine receipt-list columns works in both directions.
- Receipt search: location, member number, receipt number and lender searches work. Grade searches and many date searches return wrong rows.
- Fed the script exports with rows missing: one case gave a raw Python traceback instead of a STOPPED message. Nothing was written.

Inspector 2:

- I wrote my own replay of the event export (84 repeated rows dropped, months cut at midnight Central). It gives 245 receipts and 5,942,283.11 bu at Oct 31, which matches the contract state file. Sep 30 and the September activity match last month's PDF.
- I checked all 245 receipt rows for location, commodity, grade, bushels, holder number, date, days open and lender. There were no differences.
- I checked prior month-end counts, bushels and pledged, October movements and all 13 trend month-ends by location and commodity. There were no differences.
- I recomputed pledged value from the Oct 30 bids, rounded per receipt: Prairie Lakes \$22,241,080.23, CCC \$856,100.90, Kandi Valley \$255,313.20. All match the page.
- Capacity is right: Granite Falls uses the superseding 1,650,000 bu line, and Maynard is 740,000 bu with the approved pile (82.6%, or 103.6% without it, as the message says).
- I searched the HTML for names and addresses. No member names were found, only the co-op and the lenders.
- Running build\_dashboard.py for 2026-10 reproduces the submitted HTML byte for byte.
- I ran a made-up November with a new receipt, a new bids sheet and a new state file. It built correctly, left out an event stamped exactly at midnight Central, and stopped with a clear message when a holder was not in the address book.
- In Chrome I tested the location and commodity filters, reset, search, and sorting on every column in both directions. All worked.
- I printed to PDF in greyscale unfiltered and with five filter settings. Each came to two letter pages, and the pages I viewed (unfiltered and Appleton oats) were readable with the commodity fills distinct.
- I compared the logo on the page with the supplied SVG. The file is identical, but the page's CSS changes its text colours.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. At Oct 31, 2026 midnight Central: 245 open receipts, 5,942,283.11 bu outstanding. From replaying 3,521 unique events (duplicates removed on tx\_hash + log\_index) before 2026-11-01T05:00Z; equals totalSupply 245 and totalBushels 594228311 in the contract state file. Change from Sep 30: +94 receipts, +2,503,316.25 bu.
   - The work **agrees**
2. Pledged: 121 receipts, 4,367,863.06 bu, 73.5% of outstanding (Sep 30: 83 receipts, 2,322,901.06 bu, 67.5%). Not pledged: 1,574,420.05 bu (Sep 30: 1,116,065.80).
   - The work **agrees**
3. Receipted bushels against licensed capacity: Montevideo 1,242,490.06 (67.2% of 1,850,000); Granite Falls 1,089,418.09 (66.0% of 1,650,000, the capacity effective Aug 17, 2026); Clara City 1,131,084.56 (65.8% of 1,720,000); Maynard 611,112.40 (82.6% of 740,000 including the 150,000 ground pile); Appleton 791,746.41 (63.9% of 1,240,000); Benson 1,076,431.59 (72.7% of 1,480,000).
   - The work **agrees**
4. October roll-forward, all commodities: opening 3,438,966.86 (ties to September PDF) + issued 3,776,458.90 - loaded out 992,769.81 (including 3 partial deliveries) - settled 279,962.92 - net corrections 409.92 = closing 5,942,283.11. Both legs of the four reason-3 void-and-replace transactions go in corrections only.
   - The work **agrees**
5. Closing by commodity: corn 3,655,244.95; soybeans 1,328,551.22; HRS wheat 882,486.56; oats 76,000.38. Issued: corn 2,732,728.57; soybeans 843,543.91; wheat 183,079.58; oats 17,106.84.
   - The work **agrees**
6. Pledged by lender at location bids of Oct 30: Prairie Lakes AgCredit 75 receipts, 4,146,668.73 bu, \$22,241,080.22; CCC 35, 176,944.22 bu, \$856,100.88; Kandi Valley State Bank 11, 44,250.11 bu, \$255,313.20; total \$23,352,494.30.
   - The work **differs, and the work is right**: Receipts and bushels match; dollars differ by 1 to 3 cents because each receipt is rounded, as the README states.
7. Age from issueDate to Oct 31: 0-30 days 126 receipts, 3,527,212.00 bu; 31-90 83, 1,607,790.39; 91-180 13, 252,875.37; 181-365 16, 321,638.08; over 365 7, 232,767.27 (receipts 1080, 1092, 1115, 1137, 1141, 1164, 1213).
   - The work **agrees**
8. Month-end trend totals, bu: Oct 2025 3,972,687.78; Nov 5,249,899.29; Dec 5,527,481.57; Jan 2026 5,478,097.94; Feb 4,897,569.56; Mar 4,229,015.41; Apr 4,106,793.86; May 3,799,979.58; Jun 3,106,845.14; Jul 2,629,286.06; Aug 2,855,032.12; Sep 3,438,966.86; Oct 5,942,283.11.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
