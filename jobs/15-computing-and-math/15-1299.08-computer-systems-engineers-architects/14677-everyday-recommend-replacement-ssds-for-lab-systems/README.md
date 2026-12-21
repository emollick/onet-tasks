# Recommend replacement SSDs for lab systems

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Computer Systems Engineers/Architects](../README.md) › everyday assignment for O\*NET task 14677

> **O\*NET task:** Investigate system component suitability for specified purposes, and make recommendations regarding component use.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Check ten quoted solid-state drives against the needs of a lab's test-cell, database and archive machines, then recommend what to buy, with costs. |
|:---|:---|
| Employer (invented) | Box Springs Emissions Laboratory, Inc., Riverside, CA |
| To hand over | Word recommendation (2 to 4 pages) and supporting Excel workbook |
| Time a person needs from scratch | **14 hours** (three estimates: 13, 14, 14) |
| Left for a person after the AI | **10 minutes**, so 98.8% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 10 minutes, 10 minutes, 10 minutes) |
| Mistakes that matter | **1** |
| The AI worked for | 9 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Andre Vandenberg <avandenberg@boxspringsemissions.com>  
> **To:** Lori Bergstrom <lbergstrom@boxspringsemissions.com>  
> **Date:** Tuesday, July 14, 2026, 10:52 AM  
> **Subject:** Which SSDs for the DAQs, SQL1 and ARC1
>
> Lori,
>
> Two minutes before the CARB call, so quick. We're replacing the data drives in all four DAQ hosts, SQL1 and ARC1 over the August 8-9 shutdown. Henry at Magnolia quoted ten drives and sent the datasheets. I need to know which of them are actually fit for which machine, and what we should buy.
>
> Please go through every quoted drive against each of the three jobs (DAQ, SQL1, ARC1) using our drive standard and the real write numbers, not the marketing. For each job: which ones are OK, which aren't and why, the one you'd buy, and how many including spares. Then the order total with tax and delivery. Diana has set aside \$12,500 all in.
>
> Henry is also pushing one drive for everything at a discount. It's tempting, and Diana will ask. Give her a straight answer on that, and if there's a better way to cut down on part numbers tell me what it would cost.
>
> Send me:
>
> 1. A recommendation in Word, 2 to 4 pages, that Diana can read and sign. Put the answer up top. She's not going to wade through TBW math.
> 2. The Excel workbook behind it, with live formulas, so Terry can check it and we can reuse it next time.
>
> Attached: SMART log for the quarter, two weeks of iostat, the inventory, storage tickets, the standard, quote and datasheets. In the iostat file, DAQ is the md mirror, and SQL1 and ARC1 are the whole array as the OS sees it, so not per drive.
>
> Need it by end of day Thursday so the order can go out Friday.
>
> Thanks, running
>
> Andre

Files that came with it ([all of them as text](inputs-as-text.md)):

- [IT-STD-06\_drive\_selection\_rev3.docx](inputs/IT-STD-06_drive_selection_rev3.docx) · Word document, 37 KB
- [iostat\_2026-06-22\_to\_07-05.csv](inputs/iostat_2026-06-22_to_07-05.csv) · CSV table, 511 KB
- [lab\_storage\_inventory.xlsx](inputs/lab_storage_inventory.xlsx) · Excel workbook, 9 KB
- [quote\_MTS-26-0719.pdf](inputs/quote_MTS-26-0719.pdf) · PDF, 3 KB
- [smart\_weekly\_2026Q2.csv](inputs/smart_weekly_2026Q2.csv) · CSV table, 27 KB
- [ssd\_datasheets.pdf](inputs/ssd_datasheets.pdf) · PDF, 14 KB
- [storage\_tickets.csv](inputs/storage_tickets.csv) · CSV table, 2 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Drive\_Recommendation\_2026-08.docx](output/Drive_Recommendation_2026-08.docx) · Word document, 40 KB
- [Drive\_Selection\_Workbook\_2026-08.xlsx](output/Drive_Selection_Workbook_2026-08.xlsx) · Excel workbook, 503 KB

Drive\_Recommendation\_2026-08.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Drive_Recommendation_2026-08.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Drive_Recommendation_2026-08.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Andre,
>
> I've done the Word recommendation for Diana (3 pages, with a signature block) and the Excel workbook behind it. **Buy 20 drives for \$11,220.15 with tax and delivery, \$1,279.85 under Diana's \$12,500.**
>
> | Job | OK | Buy | Installed + spare | Amount |
> |---|---|---|---|---|
> | DAQ | KD310 1.92 and 3.84 TB, KD330 960 GB and 1.92 TB | KD310 1.92 TB | 8 + 1 | \$2,961 |
> | SQL1 | KD330 1.92 TB, S730 (arrives after the shutdown) | KD330 1.92 TB | 4 + 1 | \$2,575 |
> | ARC1 | KD310 3.84 TB, Q210 | Q210 7.68 TB | 5 + 1 | \$4,740 |
>
> Each pick meets the whole standard and is the cheapest that does. The reasons for every rejected drive are in both files.
>
> **Henry's one-drive offer: no.**
> - SQL1 would wear those drives out in about three years.
> - ARC1 would get no more space than it has now, and would be full before the end of 2027.
> - The offer comes to \$7,523.74 with the three spares our standard requires. Adding the right SQL1 and ARC1 drives later brings it to about \$15,500.
>
> **Fewer part numbers:** using the KD330 1.92 TB in the DAQs and SQL1 gets us down to two. It costs \$1,820.48 more and goes \$540.63 over budget, so I don't recommend it. It would fit the budget if Henry dropped that drive from \$515 to \$479.
>
> **Near miss:** the 960 GB KD310 would save \$1,214 in the DAQs, but it falls about 12% short on endurance in DAQ-3. It would need a signed exception, and I don't recommend one.
>
> **Before Friday's order**
> 1. Ask Henry to confirm in writing that the KD330 and Q210 work with the 9361-8i RAID cards. The datasheets don't say.
> 2. Ask whether his lead times include shipping. The Q210 is the tightest, at 10 business days (July 31).
> 3. Ask for the DAQ drives first. They're in stock, and DAQ-3 is already at 102% of rated life.
>
> **Before the shutdown**
> - All eight ARC1 bays are full, so its 9.4 TB has to be copied off and back. That is about a day each way if the network is 1 Gb/s, which is my assumption.
> - DAQ-3 peaked at 64 C. The standard's limit for these drives is 65 C, so a hotter SC03 cell would put any of them out of spec.
>
> I dated the recommendation July 16 and left the signer's name and title blank. Terry should start with the Notes tab; he needs Excel 2019 or later.
>
> Files are in output/:
> - Drive_Recommendation_2026-08.docx
> - Drive_Selection_Workbook_2026-08.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 10 minutes | 1 | 0 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The drive choices, quantities and \$11,220.15 total agree with the logs, standard and quote, and Diana's questions get clear answers. The one confirmed fault affects only a blank setting on some future job, not this order.
- **Nothing** (counts). The drive choices, quantities and total agree with the quote, the standard and the measured logs, and the memo is ready to sign. The one known formula flaw needs an unusual future setup and doesn't touch this order.
- **Nothing**. The drive choices, quantities and \$11,220.15 total match the quote, the standard and the measured logs, and the memo is ready to sign. The blank-count flaw only affects an unusual future reuse, not this order.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The workbook says a blank drive count will be worked out for any layout, but it always uses the archive server's rule. For a mirrored database array with more bays it can suggest five drives, when six are needed. This order is unaffected. *(does not work)*

The verdict: The recommendation is sound and ready to sign: the right drive for each job, correct quantities and total, and a clear no to the one-drive offer. The only fault is an automatic drive count in the workbook that could mislead on some future layouts.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It picks the right drive for each job from the real write logs and puts a signable answer, with the exact total, at the top. | It picks the right drive and count for each job from the real write logs, and puts a signable \$11,220.15 answer at the top. | It picks the right drive and count for every job from measured writes, and puts a signable answer and exact total at the top. |
| What holds it back | The workbook's automatic drive count uses the archive server's rule for every layout, which could mislead someone reusing it for a mirrored array. | The workbook's automatic drive count only follows the archive server's layout rule, so reusing it for a larger mirrored array could mislead. | The workbook's automatic drive count applies the archive server's rule to every layout, which could mislead someone reusing it for a mirrored array. |
| Why this grade | The drive choices, spares and total are right, and the discount offer gets a clear, costed no. The manager can sign a three-page memo, and the live workbook can be checked. The one flaw doesn't affect this order. | Every quoted drive is correctly judged for every machine, the order total is right, and the discount offer gets a straight, costed answer. The one flaw does not touch this order. Most professionals would miss something here. | All ten drives are judged correctly for all three jobs, the total is right and under budget, and the discount offer gets a clear, costed no. The only slip found does not affect this order. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The drive choices, quantities and total are right and match the standard, quote and logs. The returns note is incomplete, but the memo already requires written compatibility confirmation before ordering, so nobody would act differently.
- **Nothing** (the middle answer). The drive choices, quantities and total check out against the logs, standard and quote. The returns note understates the risk, but the memo already requires written compatibility confirmation before ordering, so nobody would act differently.
- **Nothing**. The drive choices, quantities and total match the logs, standard and quote. The returns line understates the risk on opened drives, but the memo already requires written compatibility confirmation before ordering, so nobody would act differently.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **10 minutes**. Rewrite the memo's RAID card warning: only unopened drives can go back within 30 days, so \$7,315 is at risk; require written compatibility or return cover before ordering.
- **10 minutes** (counts). Rewrite the memo's RAID card warning to say only unopened drives can be returned, within 30 days, so opened incompatible SQL1 and ARC1 drives could cost up to \$7,315 before tax.
- **10 minutes**. Rewrite the memo's RAID card warning to say only unopened drives can be returned, within 30 days, so opened incompatible ones could cost up to \$7,315 before tax.

### Confirmed mistakes

Mistakes that matter:

1. The memo warns that the RAID cards might not accept the new drives, then says only that returns cost 10%. The quote takes back only unopened drives, within 30 days, so drives opened and found incompatible could cost their full price, up to \$7,315 before tax. *(fact or figure)*

The verdict: The drive choices, quantities, \$11,220.15 total and refusal of the one-drive offer are all correct and backed by a working spreadsheet. The one fault is that the memo understates the return risk: opened drives cannot be sent back at all.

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
| What it does best | It picks the right drive for each job from real write logs, with correct spares, totals and a workbook that can be checked line by line. | It tests all 30 drive-and-job pairings against the standard using real write data, and reaches a correct, in-budget order that Diana can sign. | It picks the right drive for each machine from the real write logs, priced exactly, with a live workbook that shows every test. |
| What holds it back | It understates the return risk: opened drives that the RAID cards reject could not go back at all, not merely at a 10% fee. | It understates the risk if the RAID cards reject the drives, because opened drives cannot be returned at all under the quote. | It understates the return risk: opened drives that the RAID cards reject could not be returned at all, not just at a 10% fee. |
| Why this grade | The picks, quantities and cost agree with the logs, standard and quote, and the manager can sign it. The return-terms slip matters less because the memo says to get written compatibility confirmation before ordering. | The picks, quantities and total are right, the discount offer gets a clear no, and the workbook can be checked and reused. The return-terms slip is softened by advice to get written compatibility confirmation before ordering. | The drive choices, spares and total are right, and the manager gets a clear answer she can sign. The return-policy slip matters, but the memo already says to get written compatibility confirmation before ordering. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed per-drive writes from the SMART log with unit conversions over 91 days: DAQ-3 0.706, SQL1 2.905, ARC1 0.046 TB/day (0.092 on 5 drives). All match.
- Recomputed five-year endurance need (multiplier 2,785.45): DAQ 1,967 TB, SQL1 8,092 TB, ARC1 257 TB. All match.
- Recomputed iostat peaks per drive: DAQ 211 MB/s and 1,520 IOPS, SQL1 206 MB/s and 7,425 IOPS, ARC1 86 MB/s and 363 IOPS on 5 drives. All match.
- Checked all 30 drive and job verdicts and their stated reasons against the standard, datasheets and inventory. All correct.
- Checked capacity, RAID layout, drive counts, bays, spares and the 64 C temperature headroom. All correct.
- Recomputed the order: \$10,276.00 goods, \$899.15 tax, \$45.00 delivery, \$11,220.15 total, \$1,279.85 under budget. Correct.
- Recomputed the one-drive offer (\$7,523.74, about \$15,500 after the second purchase, about 3.0 years on SQL1, ARC1 full in about 1.3 years). Correct.
- Recomputed the two-part option (\$13,040.63), the shared-spare option (\$12,480.56), the \$479 break-even, and the \$1,214, \$1,950 and \$570.94 differences. Correct.
- Checked lead-time dates, ticket facts, the 33 power losses, 102% life used on DAQ-3 and the one-day copy time. Correct.
- Compared the workbook's raw data tabs with the input CSVs cell by cell: no differences.
- Recalculated the workbook in LibreOffice: no value changed. Changing a drive choice, a price and the growth rate flowed through correctly and the self-checks responded.
- Viewed all three Word pages and an overview of the first 12 of 14 workbook page images: 3 pages, answer at the top, signature block present, nothing cut off or overlapping.
- Compared the return terms in the Word document with the quote: incomplete.

Inspector 2:

- Recomputed writes per drive from the raw SMART log, converting all three counter units. DAQ-3 0.706, SQL1 2.905 and ARC1 0.046 TB/day all match the workbook.
- Recomputed five-year endurance need with 10% growth and the 1.25 margin. DAQ 1,967 TB, SQL1 8,092 TB, and ARC1 on five Q210s 257 TB all match.
- Recomputed iostat 10-second peaks and split them per drive for RAID 1, 10 and 6. They match, and every pass or fail against the 70% limit is right.
- Checked all 30 drive and job verdicts against the standard, datasheets and inventory (fit, power-loss protection, capacity, temperature, warranty). All are right.
- Recomputed the order: 20 drives, \$10,276.00 + \$899.15 tax + \$45 delivery = \$11,220.15. Correct, and spares follow the one-per-eight rule.
- Recomputed the one-drive offer (\$7,523.74, about \$15,500 with the second purchase), the two-part option (\$13,040.63), the shared-spare option (\$12,480.56) and the \$479 break-even price. All correct.
- Checked the one-drive claims: SQL1 worn out in 3.0 years, ARC1 82% full at the start and full in about 1.3 years. Correct.
- Compared the Data\_SMART and Data\_iostat tabs with the source CSVs cell by cell. No differences.
- Recalculated the workbook in LibreOffice. No differences from the saved values.
- Changed the DAQ pick, ARC1 growth and write growth in the workbook. Totals, spares and self-checks updated correctly.
- Checked lead-time dates, ticket facts, the 33 power losses and the quote terms against the inputs. All match except the return terms.
- Viewed the three Word pages and most of the workbook page images. The memo is 3 pages, readable, with the answer at the top and a signature block.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. DAQ: buy KD310 RI 1.92 TB, 8 installed + 1 spare = 9 x \$329 = \$2,961. Sized on DAQ-3 at about 706 GB/day per drive; x 365 x 6.1051 (10% yearly growth) x 1.25 = about 1,967 TB against 3,504 TBW. Also OK but dearer: KD330 960 GB (\$3,321), KD330 1.92 TB (\$4,635), KD310 3.84 TB (\$5,265). Not OK: KD310 960 GB (1,752 TBW), both C70s (no power-loss protection, 600 and 1,200 TBW; the 1 TB also misses sustained write), S730 and N740 (wrong interface and 15 mm height), Q210 (240 MB/s x 70% = 168, below the 211 MB/s peak).
   - The work **agrees**
2. SQL1: buy KD330 MU 1.92 TB, 4 installed + 1 spare = 5 x \$515 = \$2,575. About 2,904 GB/day per drive gives about 8,090 TB over five years with margin, against 10,512 TBW. Forecast 1.86 TB on 3.84 TB usable is 48%. Peak per drive is half the array figure: 206 MB/s and 7,425 IOPS, both well under 70% of rating. S730 1.6 TB also passes (8,760 TBW) but costs \$4,525 and its 6 to 7 week lead time misses August 8-9. KD310 3.84 TB fails at 7,008 TBW; KD310 1.92 TB fails at 3,504; both 960 GB drives fail on capacity (97% full) and endurance; N740 does not fit; C70s and Q210 fail several requirements.
   - The work **agrees**
3. ARC1: buy Q210 7.68 TB, 5 drives in RAID 6 + 1 spare = 6 x \$790 = \$4,740. Forecast is 9.4 + 5 x 1.6 = 17.4 TB, so at least 21.75 TB usable is needed; 5 drives give 23.04 TB (75.5% full) and leave 3 bays free. Reworked writes are about 82 to 147 GB/day per drive depending on stripe behavior, or about 230 to 411 TB with margin, under even the 701 TBW worst-case rating. KD310 3.84 TB also passes with 8 drives + 1 spare (\$5,265) but fills every bay. All smaller drives fail on capacity within 8 bays; N740 does not fit.
   - The work **agrees**
4. Order total: \$2,961 + \$2,575 + \$4,740 = \$10,276.00; tax at 8.75% \$899.15; delivery \$45.00; total \$11,220.15, which is \$1,279.85 under the \$12,500 set aside. All three parts are available within 10 business days, in time for August 8-9 if ordered July 17.
   - The work **agrees**
5. Henry's one-drive offer (KD310 1.92 TB everywhere at \$299) should be declined. It suits the DAQ hosts only. In SQL1 the rated 3,504 TBW is far below the 8,090 TB needed (at today's unadjusted rate it is used up in about 3.3 years). In ARC1 8 drives give 11.52 TB, the same as today's full array. No single quoted drive passes all three jobs.
   - The work **agrees**
6. Best way to cut part numbers: KD330 1.92 TB in both DAQ and SQL1 (12 installed + 2 spares = 14 x \$515 = \$7,210) plus the Q210s. Goods \$11,950, all in \$13,040.62, which is \$1,820.47 more than the recommendation and \$540.62 over the set-aside. Using KD310 3.84 TB in DAQ and ARC1 instead comes to \$14,296.69.
   - The work **agrees**
7. Highest logged drive temperature is 64 C on DAQ-3, so a 70 C rating meets the 5 C margin with 1 C to spare; worth watching cooling in that rack.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
