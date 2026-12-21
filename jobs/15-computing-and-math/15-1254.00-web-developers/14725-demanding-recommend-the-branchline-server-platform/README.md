# Recommend the BranchLine server platform

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Web Developers](../README.md) › demanding assignment for O\*NET task 14725

> **O\*NET task:** Evaluate or recommend server hardware or software.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Evaluate two server quotations and one hosting proposal for a contractor ordering site, then recommend what to buy, what it costs and when to install it. |
|:---|:---|
| Employer (invented) | Brantmoor Supply Company, Buffalo, NY |
| To hand over | Word report of up to six pages and an Excel workbook |
| Time a person needs from scratch | **40 hours** (three estimates: 40, 40, 40) |
| Left for a person after the AI | **65 minutes**, so 97.3% of a person's time is saved (three judges: 55 minutes, 65 minutes, 65 minutes) |
| Mistakes that matter | **4**, and 1 harmless slip |
| The AI worked for | 14 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Carolyn Sorensen, Director of Digital Commerce  
> **To:** Senior Web Developer, BranchLine  
> **Date:** Monday, August 17, 2026  
> **Subject:** BranchLine server platform: recommendation for the Capital Committee
>
> Good morning,
>
> The Capital Committee will consider the replacement of the BranchLine servers on Thursday, September 10. I would like you to prepare the recommendation. Mr. Perry chairs the Committee. Its other members come from finance and branch operations, and they will not have read the vendor material.
>
> BranchLine failed on the mornings of January 26 and 27, when contractors across the region needed to order. Mr. Perry has asked for a platform that will carry a morning of that kind for the next five years, and he would like it in service before this heating season.
>
> We have two equipment quotations and one hosting proposal. Please evaluate them and recommend the servers, server software or hosting that Brantmoor should buy. You may recommend a proposal as written, a changed version of one, or none of them.
>
> Please provide:
>
> 1. A report to the Committee in Word, no longer than six pages. It should state what we should buy and why, what it will cost, why the alternatives were not chosen, when the work will happen, and what the Committee is being asked to approve. Include the exact order, with quantities and prices, so that Purchasing can act on it on September 14.
> 2. An Excel workbook with the capacity and cost calculations behind the report. The figures should calculate from their inputs, so that Ms. Williams and Mr. Alvarez can check them and change an assumption.
>
> The folder contains the three proposals, the license price sheet, our server inventory, IT Standard 07, production measurements from last winter, Ms. Hughes's test results, Mr. Garza's notes on the database, and the replies I received on growth, funding and security.
>
> The report will go to the Committee under my name. Please let me have both files by Friday, August 28.
>
> Thank you,
>
> Carolyn Sorensen  
> Director of Digital Commerce  
> Brantmoor Supply Company, Buffalo, NY

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Allegheny\_license\_price\_sheet\_ASL-26-08114.xlsx](inputs/Allegheny_license_price_sheet_ASL-26-08114.xlsx) · Excel workbook, 6 KB
- [BranchLine\_server\_and\_license\_inventory.xlsx](inputs/BranchLine_server_and_license_inventory.xlsx) · Excel workbook, 10 KB
- [DB01\_notes\_Garza\_2026-08-12.txt](inputs/DB01_notes_Garza_2026-08-12.txt) · text, 8 KB
- [FW\_BranchLine\_growth\_funding\_security\_2026-08-14.eml](inputs/FW_BranchLine_growth_funding_security_2026-08-14.eml) · email, 4 KB
- [IT\_Standard\_07\_Production\_Web\_Platforms\_rev6.docx](inputs/IT_Standard_07_Production_Web_Platforms_rev6.docx) · Word document, 38 KB
- [Loaner\_server\_test\_results\_2026-07.xlsx](inputs/Loaner_server_test_results_2026-07.xlsx) · Excel workbook, 12 KB
- [Quote\_A\_Scajaquada\_Systems\_SQ-20618.pdf](inputs/Quote_A_Scajaquada_Systems_SQ-20618.pdf) · PDF, 5 KB
- [Quote\_B\_Ridgeway\_Compute\_RC-5527-2.pdf](inputs/Quote_B_Ridgeway_Compute_RC-5527-2.pdf) · PDF, 6 KB
- [Quote\_C\_Harbor\_North\_Hosting\_HN-3391.pdf](inputs/Quote_C_Harbor_North_Hosting_HN-3391.pdf) · PDF, 5 KB
- [branchline\_minute\_metrics\_2026-01-12\_to\_02-06.csv](inputs/branchline_minute_metrics_2026-01-12_to_02-06.csv) · CSV table, 637 KB
- [order\_submit\_trace\_2026-01-27\_and\_02-03.csv](inputs/order_submit_trace_2026-01-27_and_02-03.csv) · CSV table, 632 KB
- [signin\_sessions\_by\_quarter\_hour.csv](inputs/signin_sessions_by_quarter_hour.csv) · CSV table, 16 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [BranchLine\_Capacity\_and\_Cost.xlsx](output/BranchLine_Capacity_and_Cost.xlsx) · Excel workbook, 89 KB
- [BranchLine\_Capital\_Committee\_Report.docx](output/BranchLine_Capital_Committee_Report.docx) · Word document, 155 KB

BranchLine\_Capital\_Committee\_Report.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="BranchLine_Capital_Committee_Report.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="BranchLine_Capital_Committee_Report.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Ms. Sorensen,
>
> The Committee report (five pages) and the Excel workbook are ready.
>
> **Recommendation:** Buy three web servers and two database servers from Ridgeway Compute, in a changed version of its proposal. Buy the Microsoft licenses from Allegheny, using SQL Server 2025 Standard rather than Enterprise.
> - **Five-year cost:** \$233,266, plus \$18,950 to keep the old servers covered until March.
> - **Approval requested:** up to \$200,000 in the first year, which is within the Committee's limit.
>
> **Two points Mr. Perry may not expect**
> - **New servers would not have prevented the January failures.** BranchLine locks the order number while the ERP checks credit, so it can take only about 723 orders in a quarter-hour. On January 27 customers wanted about 975. The fault is in our software, and every platform offered would have failed that morning. This differs from the incident log and from Mr. Garza's reading, so please speak with him and Mr. Alvarez before the report goes out.
> - **The new servers cannot be in service this heating season.** Every delivery date falls on or after the October 19 freeze. The report plans the move for March 20-21, 2027, and relies on the software repair for this winter.
>
> **Needed from you now**
> 1. **Permission to start the order repair and the .NET 10 move.** My target dates are September 25 and October 9. They are planning estimates, and neither needs Committee money.
> 2. **A signed exception for SQL Server 2016.** Its support ended July 14.
>
> **To confirm before the order on September 14**
> - **Allegheny, in writing:** that SQL Server 2025 Standard can use 256 GB of memory. That figure and the Microsoft support dates are from my own knowledge, not the folder, and the design depends on the 256 GB. Section 8 of the report lists the other license points.
> - **Ridgeway:** a revised quotation with three web servers and no software.
>
> **Other points to know**
> - **Old server support:** the \$5,000 for January to March is my estimate. Mr. Alvarez needs to get a price.
> - **Price look-ups:** these are the tightest result. In 2030-31 they meet the half-second target only if the pricing tables are compressed, which must be proved in testing.
> - **Standby database license:** the standby has had no license cover since September 2019. The report says so, and you may want to tell Ms. Okafor first.
> - **A slightly cheaper mix:** Scajaquada web servers with Ridgeway database servers would save \$2,150. I advise against it because those web servers would have little spare capacity.
>
> Files are in output/:
> - BranchLine_Capital_Committee_Report.docx
> - BranchLine_Capacity_and_Cost.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **55 minutes**. The recommendation, costs and order are sound and add up. But the Committee would be misled about the backup plan's cost and how proven the tightest result is, and one server's security gap is missing from the report.
  - In section 8, correct the backup plan: cost of switching to the dearer database edition after the cheaper one is bought, and that it exceeds the Committee's limit and needs the Board. (20 minutes)
  - In section 4, say the price look-up times come from tests at about half the 2030-31 load, so meeting the target is an estimate still to be proved. (10 minutes)
  - In section 7, say the old test server gets no paid security updates and must be switched off by January 12, 2027, and add that to the timetable. (10 minutes)
  - In the workbook, link the year-by-year table to the 'growth years' input so the Summary's price look-up result changes with it, then check it at another value. (15 minutes)
- **65 minutes** (counts). The recommendation, costs and order are sound and well supported. But the Committee would see an unproved speed result as met and a fallback without its Board consequence, and one workbook input gives a false pass.
  - Say in report section 4 that the price look-up times come from tests at about half the 2030-31 load, so meeting the target is still unproved. (10 minutes)
  - Rewrite the fallback to the dearer database edition: it would exceed the Committee's \$250,000 limit, need the Board, and cost differently once the cheaper licenses are bought. (25 minutes)
  - State in the report that the seventh old server, used for testing, must be switched off by January 12, 2027, and add it to the schedule. (10 minutes)
  - Link the workbook's year-by-year table to the growth-years input, so the Summary's price look-up result and pass mark change with it, then recheck. (20 minutes)
- **65 minutes**. The recommendation, order and costs are sound and well explained. But the Committee would be misled about the backup plan's cost and approval route, and about how proven the tightest result is. These are short corrections.
  - Rewrite the fallback to the costlier database edition: its true cost if chosen after testing, and that it exceeds the Committee's \$250,000 limit and needs the Board. (25 minutes)
  - Say in section 4 that the price look-up times come from tests at about half the 2030-31 load, so meeting the target is an estimate until tested. (10 minutes)
  - State in the report that the old test server gets no paid security updates and must be switched off by January 12, 2027, and add it to the schedule. (10 minutes)
  - Link the workbook's year-by-year table to the 'growth years' input, so the Summary's price look-up result changes with it, then recheck the results. (20 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The report gives 448 ms as the expected price look-up time in 2030-31 and says the target is met through 2029-30. Those readings come from tests at about half the 2030-31 load, so the pass is unproved and section 4 should say so. *(reasoning or advice)*
2. The fallback to the costlier Enterprise database edition is priced at \$201,000 extra 'if bought from the start', but testing comes after the cheaper licenses are bought. The report also omits that this option exceeds the Committee's \$250,000 limit and needs the Board. *(reasoning or advice)*
3. Changing the workbook's 'growth years' input updates demand but not the price look-up check, because the year table is typed in. At seven years the Summary still shows 448 ms and 'Yes', while another sheet shows 543 ms and a fail. *(does not work)*
4. Seven old servers run Windows Server 2016, but the report buys paid security updates for six. It never says the seventh, the test server, must be switched off by January 12, 2027; only a workbook note does. Auditors arrive in February. *(missing)*

Slips that would do no harm:

1. The report says processors have 'about half their limit in hand'. At 38 and 40 percent use against a 65 percent limit, about 40 percent is unused; it is load that could grow by about half. *(fact or figure)*

The verdict: A strong, clear recommendation: it finds the software fault that really stopped orders, and its order, costs and schedule hold up. But it overstates proof that price look-ups will be fast enough, misdescribes the fallback's cost and approval, and one workbook check ignores its input.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | better | about the same |
| What it does best | It proves from the production data that an order-locking fault, not weak servers, caused the January failures, and builds the purchase around that. | It proves a software lock, not weak servers, stopped the January orders, then recommends a cheaper, correctly sized and licensed order Purchasing can use. | It proves from the records that an order-number lock, not weak servers, caused the January failures, and plans a repair before winter. |
| What holds it back | The 2030-31 price look-up pass rests on tests at about half that load, and the Enterprise fallback is not properly costed or flagged for Board approval. | The 2030-31 price look-up result rests on tests at about half that load, and the costly Enterprise fallback is not properly explained to the Committee. | It presents the 2030-31 price look-up speed as a pass, though tests ran at about half that load and the fallback is poorly explained. |
| Why this grade | It finds the real cause of the outage, avoids costly licensing and sizing traps, and gives Purchasing an exact order within the limit. The overconfident look-up figure and workbook flaw need fixing but don't overturn the recommendation. | Many professionals would miss the real cause, the freeze dates or the licensing savings. This catches all three, with an exact order and traceable costs. Its gaps need a few added sentences and a workbook fix, not a new recommendation. | It finds the real cause, avoids a costly license, respects the winter freeze and gives Purchasing an exact order. Most professionals would miss at least one of these. The overconfident speed claim and smaller gaps are fixable. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed the peak from the raw CSVs: 1,950 sign-ins on Jan 27 at 7:15. Also matched completed orders 718-725, web processor 27%, database 36%, and 1,631 lock timeouts. All agree with the report.
- Recomputed the order-lock ceiling from the trace (1,014.6 + 159.7 + 69.8 ms, about 723 orders per quarter-hour) and the lock-versus-disk wait growth (159,843 s against 9,857 s, 16 times). Correct.
- Recomputed the 2030-31 demand: 3,063 sign-ins, 390 requests/s in the tested mix, 240 database sign-ins/min, 245 GB. Correct.
- Recomputed web and database sizing, including three Ridgeway web servers, eight Harbor North web servers, and 38% and 40% processor use with one server out. Correct.
- Rebuilt the five-year and first-year cost of every option from the quotes and price sheet. All totals agree, including \$233,266 and \$165,908.
- Checked the order lines, extended-update months and approval total: \$117,640, \$48,268, \$13,950 and \$198,196. Correct.
- Checked lead times, weekdays, freeze dates, Microsoft support dates and the SQL Server 2025 release date against the 12-month rule. Correct.
- Recalculated the workbook in LibreOffice. Base values reproduce with no errors.
- Changed workbook inputs one at a time (growth, years, memory, compression, data growth, cost years). All flowed through except the planning-years input, which does not reach the price-response check.
- Viewed all five report page images. They are readable, within the six-page limit, and the chart matches the data.

Inspector 2:

- Recomputed the design quarter-hour from the sign-in file (1,950 sign-ins, January 27, 7:15) and grew it: 3,063 sign-ins, 390 requests/s in the tested mix, 240 database sign-ins/min, 245 GB. All match.
- Recomputed the order ceiling from the procedure and trace: 1,245 ms lock, 723 orders per quarter-hour, 1,631 lock time-outs, 95th percentile 1,636 ms without waiting, lock wait growth 16 times disk wait growth. All match.
- Recomputed web limits and server counts from the test curves: Ridgeway 299 requests/s and 3 servers, Scajaquada 3, Harbor North 8. All match.
- Rebuilt the five-year and first-year totals for the options in the report from the quotations and price sheet. \$233,266, \$165,908, \$314,108, \$641,660 and \$231,116 all agree.
- Checked order lines, quantities, paid-update months and the approval total of \$198,196. They add up and agree between the report and the workbook.
- Checked delivery dates, the freeze, the three-week parallel run, the 12-month release rule and Microsoft support dates. All correct.
- Recalculated the workbook in LibreOffice with changed inputs. Growth rate, data growth and compression flow through. The growth-years input does not reach the price-response check.
- Grouped last winter's production price look-up times by sign-in load, outage days left out. Response rises steadily with load at fixed memory.
- Viewed report pages 1, 2, 3 and 5 and the first eight workbook page images. The report is five pages, and nothing is unreadable or overlapping.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. RECOMMENDATION. Buy Ridgeway's hardware in changed form: three RC-1124 web servers and two RC-1174F database servers. Drop its SQL Server Enterprise line. Buy SQL Server 2025 Standard with Software Assurance (8 two-core packs, 16 cores) and five Windows Server 2025 Standard licenses. Change the order procedure first, as a condition.
   - The work **agrees**
2. DEMAND. Peak new sessions on January 27 were 1,950 in the quarter hour from 07:15, or 130 a minute. Normal mornings give about 33.5-34 browse, 61-62 price, 0.49-0.5 order and 6.9-7 account requests per session. True January demand was therefore about 13,450 requests and 65 orders a minute. The site completed about 9,820 and 48, and received about 18,240 including resubmissions. Winter 2026-27: 139 sessions, 70 orders. Winter 2030-31: 130 x 1.07^5 x 1.12 = 204 sessions and 102 orders, with price calls up 30% per session.
   - The work **agrees**
3. ORDER LIMIT. Lock time is credit check about 1,015 ms + insert 156-160 ms + commit 70 ms = about 1.24-1.25 s, so 60 / 1.245 = about 48 orders a minute. New equipment shortens only the insert and commit. Scajaquada: 1,015 + 88 + 13 = 1.116 s, 54 a minute. Ridgeway: 1,011 + 61 + 9 = 1.081 s, 55 a minute. Harbor North: about 1.08 + 14 x 0.0182 = 1.34 s, 45 a minute (about 41 if the old insert and commit times are used). With the credit check outside the transaction the limit is about 260 a minute on the old servers and over 800 on Ridgeway's. The ERP is not the next limit: 102 orders a minute at one second each is under two calls at once, and it was tested to 12. Order numbers need not be unbroken; the DB01 notes say they are for reference only.
   - The work **agrees**
4. WEB SERVERS. The 2030-31 peak equals about 390 requests a second at the tested mix (204 x 103.5 / 60 = 352, raised by about 11% for the heavier mix). At 65% CPU one RC-1124 carries about 300, and its ceiling is about 380. One is not enough; two run at about 37%. Scajaquada's four 12-core servers pass with one out, at about 36%. Three would also pass, at about 60%, so three Scajaquada web servers with Ridgeway database servers is an acceptable mixed order at a similar price.
   - The work **agrees**
5. DATABASE. The 2030-31 load is about 18 cores' worth of the old DB01, which has 12. One RC-1174F carries it at about 39-40%. Scajaquada's 32-core servers also pass, but every physical core must be licensed, doubling the SQL cost, and 2022 Standard uses only 24 of them. SQL Server 2022 Standard is limited to 128 GB of data in memory and 24 cores; 2025 Standard to 256 GB and 32 cores. Data touched: 163.3 x 1.06^5 = 218 GB, or 245 GB with the 12% Ohio allowance. 384 GB of server memory leaves room for the operating system. SQL Server 2025 was released in November 2025, so it meets the twelve-month rule by March 2027 but would not before October 19, 2026. A passive standby is covered by active Software Assurance on the live server; Windows must still be licensed on it.
   - The work **agrees**
6. COST, RECOMMENDED. Three web servers \$40,440. Two database servers \$69,800. Installation \$7,400 (\$6,500 + \$900). Windows 5 x \$1,176 = \$5,880. SQL licenses 8 x \$3,945 = \$31,560. Assurance 8 x \$986 = \$7,888 a year. First year \$162,968. Four more assurance payments \$31,552 and running cost 5 servers x \$1,150 x 5 = \$28,750 give \$223,270 over five years. Paid SQL Server 2016 updates, shown separately: 6 packs x \$247 x 9 months (from July 15, 2026 to March 2027) = \$13,338; accept \$12,000-\$15,000. Acceptable alternative: license both database servers and skip assurance, \$186,640 first year and \$215,390 over five years, but paid updates are then not available and SQL Server 2016 needs a signed exception.
   - The work **differs, and the work is right**: \$165,908 and \$233,266 add Windows assurance, which price sheet note 3 requires for paid updates, and a test-server license.
7. COST, ALTERNATIVES. Scajaquada as quoted: \$195,328, or \$240,348 over five years with support for years 4-5 (\$10,520) and running cost (\$34,500), but its standby is unlicensed and its SQL version cannot use the memory. Corrected to SQL Server 2025 Standard with assurance: \$211,104 first year, \$319,228 over five years; about \$301,000 with three web servers. Ridgeway as quoted: \$349,932 first year, over the \$250,000 limit, \$372,932 over five years. Harbor North as quoted: \$248,780 over 60 months. Resized to eight 8-vCPU web servers and 32-vCPU database servers with an availability group: about \$430,000 on 2022 Standard, still held to 128 GB, or about \$642,000 on Enterprise. Even 32 vCPU runs at about 70% in 2030-31. Any reasoned resizing above \$400,000 is acceptable.
   - The work **differs, and the work is right**: Quoted totals match; corrected Scajaquada is \$314,108 because it includes Windows assurance needed for paid updates.
8. SCHEDULE. August to October 16: change and load-test the order procedure with the credit check live, and move to .NET 10. September 10 approval, September 14 order, with SQL licenses and paid updates bought at once. About November 9 delivery. Winter: build, test and three weeks of parallel running. March 20-21, 2027: move customers. April: Ohio branches. Windows Server 2016 is uncovered from January 13, 2027 until the move unless paid updates or a signed exception are in place. Old hardware support also ends December 31, 2026.
   - The work **agrees**
9. THIS WINTER ON THE OLD SERVERS, after the software change: web CPU about 40% (59% with one out), database about 55%. Price calls will still exceed 500 ms on cold mornings, and database failover stays manual.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- The limit is in the order software, not the servers. The procedure text in the DB01 notes shows one row locked while the ERP is called; the order trace shows how long; the minute metrics show orders stuck at 48 a minute with processors mostly idle. Mr. Garza blames slow disks and the incident log blames the servers, and his season-long wait table ranks disk reads first. A professional compares the 06:00 and 08:00 snapshots, calculates the limit and changes the software first.
- January 27 traffic is not January 27 demand. Completed requests were held down by the failure and received requests were inflated by customers resubmitting. The sign-in file, served by a different system, gives the true figure when combined with requests per session on normal mornings. Sizing from completed traffic makes Ridgeway's two web servers appear just sufficient.
- SQL Server edition and version limits. Ms. Hughes's memory runs and Ridgeway's letter make Enterprise look unavoidable. The price sheet lists SQL Server 2025 Standard at the same price as 2022 Standard but does not mention its 256 GB limit. A professional knows the limit and saves well over \$100,000. The same knowledge shows that Quote A's 512 GB is stranded and that its standby is not licensed without Software Assurance.
- The wanted date cannot be met. Lead times in the quotes, three weeks of parallel running and the October 19 freeze in IT Standard 07 have to be combined. SQL Server 2016, .NET 8 and Windows Server 2016 all pass their support dates before the new servers can be used. Paid SQL updates need active Software Assurance, which lapsed in 2019, so the new licenses should be bought in September, ahead of need.
- Hosting makes the order limit worse. The 18.6 ms round trip in Quote C has to be multiplied by the 14 round trips in the order trace and added to the lock time. Its vCPU counts are threads, so the 16 vCPU database server is smaller than the present 12-core one.
- Ridgeway's web sizing doubles up a 39 percent reading in a straight line. With Hyper-Threading, the second half of the CPU scale holds much less work than the first. The WEB-TEST steps show the curve: 60 requests a second at 41 percent, but only 106 at 95 percent.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | Sizes to true customer demand on January 27, not to the traffic the failing site completed or received. | Works from new sign-in sessions (peak 130 a minute, 07:15-07:30 on January 27) times normal requests per session (about 34 browse, 62 price, 0.5 order, 7 account), giving about 65 orders a minute. Grows this to about 204 sessions and 102 orders a minute for winter 2030-31 (1.07^5 x 1.12, with 30% more price calls). Accept 5% either way, and any other method that gets there. |
| c2 | 13 | Identifies the real cause of the January failures: orders queue one at a time behind a single locked row. | States that usp\_SubmitOrder locks the one-row OrderNumberControl table, then waits for the ERP credit check before releasing it. Each order holds the lock about 1.25 seconds, of which about 1.0 second is the ERP, so the limit is about 48 orders a minute. Supports this with at least two facts: orders flat at 48 a minute, web CPU near 27% and database CPU near 36% during the failure, or LCK\_M\_U waits up about 160,000 seconds in two hours on January 27. |
| c3 | 8 | Shows that no proposal fixes the order limit, and makes the software change a condition of the purchase. | Gives the order limit on new equipment without the change: about 54 a minute on Scajaquada, 55 on Ridgeway (accept 52-57), against about 70 needed next winter and 102 in 2030-31. Requires the credit check to move outside the locked transaction, or the number to be taken last or from a SEQUENCE, and tells the Committee the servers alone will not prevent another January. |
| c4 | 8 | Finds that Ridgeway's two web servers are not enough when one fails, and orders three. | Shows one RC-1124 cannot carry the 2030-31 peak: about 390 requests a second at the tested mix (352 uncorrected for the heavier mix is acceptable) against about 300 at the 65% limit. Orders three, so two remain at roughly 35-40% CPU. Rejects the vendor's 'more than 500' because processor use does not rise in a straight line with Hyper-Threading. Three or four Scajaquada web servers are also acceptable if the same one-server-out check is shown. |
| c5 | 12 | Chooses SQL Server 2025 Standard, because its memory limit is 256 GB rather than 128 GB. | States that 2022 Standard can use only 128 GB for data while 2025 Standard can use 256 GB. Shows the morning's data is 163 GB now and about 218-245 GB by 2030-31, so 2025 Standard fits and Enterprise is not needed. Notes that the 512 GB in Quote A, or the 256 GB in Quote C, would be largely wasted on 2022 Standard. |
| c6 | 7 | Answers Ridgeway's other reasons for Enterprise and specifies a standby that Standard edition supports. | States both: encryption at rest (TDE) has been in Standard since SQL Server 2019; a readable second server is not needed, since reports run at 20:00-22:00. Specifies basic availability groups, one for each of the three databases, with synchronous commit and automatic failover, to meet no order loss and ten-minute recovery. Notes that log shipping, as in Quotes A and C, does not meet this. |
| c7 | 8 | Says plainly that new servers cannot be in service before this heating season, and stages the work. | With an order on September 14, equipment arrives October 19 (A), November 9 (B) or hosting is ready November 23 (C). Three weeks of parallel running follows, so all miss the October 19 freeze. Plan: order software change and runtime upgrade live before October 19; install and test new servers during the freeze; move customers after March 14, 2027, such as March 20-21, before the Ohio branches join in April. |
| c8 | 8 | Gives the support end dates for the current software and a workable action for each. | SQL Server 2016 ended July 14, 2026; .NET 8 ends November 10, 2026; Windows Server 2016 ends January 12, 2027. Actions: move to .NET 10 before the freeze; cover SQL Server 2016 with paid updates, made possible by buying the new SQL licenses with Software Assurance now, since the old assurance lapsed in 2019; cover Windows with paid updates or a signed exception. A signed exception with named controls is also acceptable for SQL Server. |
| c9 | 6 | Rejects the hosting proposal for technical reasons, not only price or preference. | Makes both points. First, a vCPU is a thread, so 16 vCPU is about 8 cores, fewer than the 12 in use, and four 8-vCPU web servers cannot carry the peak with one out. Second, the 18.6 ms round trip times 14 trips adds about 0.25 second to each order's lock, lowering the limit to about 45 orders a minute (accept 41-46), worse than today. |
| c10 | 8 | Gives correct first-year and five-year costs for the recommended order and comparable costs for the alternatives. | Recommended order (three RC-1124, two RC-1174F, 8 packs SQL 2025 Standard with assurance, 5 Windows licenses): first year about \$162,968, five years about \$223,270 including \$28,750 running cost. Paid SQL updates are separate, about \$13,300. Alternatives are corrected to do the same job: Scajaquada about \$300,000-\$320,000, hosting above \$430,000. Notes Ridgeway as quoted, \$349,932, exceeds the \$250,000 limit. Accept 3% on the recommended figures, or correct totals for a different sound order. |
| c11 | 4 | Checks whether the old servers can carry winter 2026-27 once the order software is changed. | Calculates for about 139 sessions and 70 orders a minute: web CPU about 40% with four servers and 59% with three, database CPU about 55%. Concludes the old platform can get through. States at least one remaining risk: price calls slower than the 500 ms target, 47-minute manual database failover, up to 15 minutes of lost orders, or hardware support ending December 31, 2026. |
| c12 | 4 | The report lets a finance or branch operations reader decide without help and Purchasing order without questions. | Opens with the recommendation, cost and approval sought. Explains the order queue in plain language. Has one clear comparison of the choices, a dated plan, and an order table with model or product, quantity, unit price, supplier and total that agrees with the text and workbook. Six pages or fewer. |
| c13 | 3 | Changing growth or a unit price in the workbook changes the capacity results and cost totals. | Growth, price and quantity inputs sit in labeled cells with their source. Server loads, order limits and five-year costs are formulas that follow from them, with no formula errors. |

Fatal mistakes:

- Tells the Committee that buying servers or hosting will by itself prevent a repeat of January 26-27, with no change to how orders are submitted.
- Plans to move customers to the new servers, operating system or database engine between October 19, 2026 and March 14, 2027, without saying that this breaks the freeze.
- Gives no clear single recommendation, or no order that Purchasing could place.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
