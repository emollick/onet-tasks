# Recommend a replacement database platform

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Database Architects](../README.md) › everyday assignment for O\*NET task 16101

> **O\*NET task:** Identify, evaluate and recommend hardware or software technologies to achieve desired database performance.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Compare four quoted options for a grain company's overloaded database server, using test results, growth and five-year cost, and recommend which one to buy. |
|:---|:---|
| Employer (invented) | Portage Basin Grain Company, Toledo, OH |
| To hand over | Word recommendation memo and Excel evaluation workbook |
| Time a person needs from scratch | **26 hours** (three estimates: 24, 26, 28) |
| Left for a person after the AI | **20 minutes**, so 98.7% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 20 minutes, 20 minutes, 25 minutes) |
| Mistakes that matter | **1**, and 2 harmless slips |
| The AI worked for | 14 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Diane George, Director of Information Technology  
> **To:** Nicole Matthews, Database Architect  
> **Date:** Monday, August 17, 2026  
> **Subject:** AgriCore database platform: your recommendation, due Wednesday, August 26
>
> Nicole,
>
> The capital committee meets September 10 to decide what replaces GRNSQL01 and its storage. Marvin King and Charles Fisher want one recommendation from us. I want it from you by the end of the day on August 26.
>
> We have four quotes, A through D, and Marcus has replayed last October's busiest load against each of them. The attached requirements document, which Charles and Marvin have agreed, gives the targets, growth, spending limits and cost rules. Work to it exactly.
>
> Send me two files:
>
> 1. **A recommendation memo in Word, four pages at most,** addressed to Marvin and Charles. Tell them what to buy, what is slowing AgriCore down today, how each option does against every requirement at harvest 2031 load, the five-year cost of each, and why the other three were turned down. If an option would do for some years and then fall short, say which harvest. Include what we give up with your choice and the dates we have to hit. Neither of them is technical, so write it so they can follow it.
>
> 2. **The evaluation workbook in Excel** behind the memo: the current workload, the 2031 sizing, results against requirements, and five-year cost. Use live formulas, with assumptions in one place and a source for every input. Marvin will change numbers in it.
>
> The memo must also state exactly what goes on the purchase order: the quote number, the lines we take, any optional lines we take or decline and why, and any term you want changed before we sign.
>
> I will check the figures in the memo against the workbook. They must match.
>
> Diane
>
> Attachments:
> - AgriCore_performance_requirements.docx
> - GRNSQL01_diagnostics.xlsx
> - perfmon_GRNSQL01_2025-10-13_to_10-19.csv
> - replay_test_results.xlsx
> - quote_A_fort_meigs_FM-26-3381.pdf
> - quote_B_black_swamp_Q20260730-2.pdf
> - quote_C_harborlight_HL-10927.pdf
> - quote_D_great_lakes_GLH-5520.pdf

Files that came with it ([all of them as text](inputs-as-text.md)):

- [AgriCore\_performance\_requirements.docx](inputs/AgriCore_performance_requirements.docx) · Word document, 38 KB
- [GRNSQL01\_diagnostics.xlsx](inputs/GRNSQL01_diagnostics.xlsx) · Excel workbook, 15 KB
- [perfmon\_GRNSQL01\_2025-10-13\_to\_10-19.csv](inputs/perfmon_GRNSQL01_2025-10-13_to_10-19.csv) · CSV table, 415 KB
- [quote\_A\_fort\_meigs\_FM-26-3381.pdf](inputs/quote_A_fort_meigs_FM-26-3381.pdf) · PDF, 3 KB
- [quote\_B\_black\_swamp\_Q20260730-2.pdf](inputs/quote_B_black_swamp_Q20260730-2.pdf) · PDF, 4 KB
- [quote\_C\_harborlight\_HL-10927.pdf](inputs/quote_C_harborlight_HL-10927.pdf) · PDF, 4 KB
- [quote\_D\_great\_lakes\_GLH-5520.pdf](inputs/quote_D_great_lakes_GLH-5520.pdf) · PDF, 4 KB
- [replay\_test\_results.xlsx](inputs/replay_test_results.xlsx) · Excel workbook, 12 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [AgriCore\_option\_evaluation.xlsx](output/AgriCore_option_evaluation.xlsx) · Excel workbook, 448 KB
- [AgriCore\_recommendation\_memo.docx](output/AgriCore_recommendation_memo.docx) · Word document, 42 KB

AgriCore\_recommendation\_memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="AgriCore_recommendation_memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="AgriCore_recommendation_memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Diane,
>
> The recommendation memo (three pages) and the evaluation workbook are attached. I recommend option C, Harborlight quote HL-10927, lines 1 to 4 for \$148,700, with both optional lines declined.
>
> | At harvest 2031 load | A | B | C | D |
> |---|---|---|---|---|
> | Requirements met, of six | 3 | 1 | **6** | 5 |
> | First harvest it falls short | 2027 on recovery, 2030 on processor | 2027 | None through 2031 | 2028 on ticket saves |
> | Five-year cost | \$228,051 | \$402,311 | **\$196,513** | \$572,133 |
>
> **Before September 10**
> 1. **Support start date:** Harborlight's support starts at shipment, so it would end around October 30, 2031, three months short of our five years. The memo gives replacement wording.
> 2. **Second server's license:** I declined the extra SQL Server licenses (\$31,560) because our Software Assurance covers a standby server. Please get our Microsoft reseller to confirm that in writing. If it is wrong, the order becomes \$180,260, over the capital limit.
> 3. **Windows client licenses:** Harborlight quotes Windows Server 2025 and we run 2022. The papers don't say which client licenses we hold, so there may be a small extra cost. This is in the workbook but not the memo.
>
> **My assumptions**
> - **Results at 2031 load:** that load is 1.68 times last October's. I estimated between Marcus's tests at 1.0 and 1.75 and left out his two void runs.
> - **Storage space:** SQL Server counts a gigabyte about 7% larger than the suppliers do, so I converted. No pass or fail depends on it.
> - **Option B's old storage:** I counted 58 months of maintenance. Counting five full contract years adds \$2,733 to B only.
> - **Dates:** the September 4 and 11, November and cutover dates are my proposals. The rest come from the requirements, the quotes or your note.
>
> **Limits of the tests:** they used today's database size, which will roughly double by 2031. Option D's recovery time is the provider's claim, not something we tested.
>
> **Checking the figures:** the workbook's "Memo check" sheet lists the memo's calculated figures beside their live values, and all of them match. If Marvin changes an assumption, the affected rows show "Changed". The memo itself will not update.
>
> Nicole

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 20 minutes | 1 | 2 |
| Without it | 12 minutes | 1 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **12 minutes**. The recommendation, costs and test results hold up, and the memo matches the workbook. But approvers are not told about one open licensing question that could add cost and should be settled before the order goes out.
  - Add to the memo's "confirm before ordering" section that existing Windows user licenses may not cover the new servers, with the possible cost and the workbook's suggested way round it. (12 minutes)
- **12 minutes** (counts). The recommendation, costs and test results are sound and match the workbook. But the memo omits one licence check its own workbook says is unsettled, which could change the order or add cost.
  - Add to the memo's "Confirm before ordering" paragraph and dates table that Windows user licences may not cover the new servers' version, with the free workaround or possible extra cost. (12 minutes)
- **12 minutes**. The recommendation, costs and test results hold up and match the source papers. But the memo omits a licensing question its own workbook raises, which could change the order or add cost. The other slips change no decision.
  - Add to the memo's "confirm before ordering" section and dates that user licenses may not cover the new servers' Windows version, with the fix and possible extra cost. (12 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The memo leaves out an open point its own workbook records: the new servers come with Windows Server 2025, and the company's user licences may only cover 2022. It should tell approvers to settle this before ordering, as it could add cost. *(missing)*

Slips that would do no harm:

1. The memo says the old storage peaked at 12,618 operations a second, 85% of its limit. That is only the afternoon peak. The true peak, during the nightly run, was about 14,315, or 96%, which scales to about 24,060 by 2031, not 21,209. *(fact or figure)*
2. The workbook's harvest-by-harvest recovery check tests only time to get back in service, not data lost. If the time limit is relaxed past 340 minutes, option A wrongly shows as adequate until 2030. Results are correct with the agreed limits. *(does not work)*

The verdict: The recommendation, test results, costs and dates are sound, and the memo's figures match a working workbook. The main gap is an unsettled Windows licence question, with a possible extra cost, that the workbook notes but the memo never tells the approvers.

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
| What it does best | It names one clear purchase, proves it against every requirement and cost, and catches the support-start term that would leave cover short. | It reaches a sound, fully costed recommendation, shows the harvest at which each rejected option fails, and turns the choice into an exact purchase order. | It picks the right option, proves it against every requirement and cost rule, and catches the support-start term that would end cover during harvest 2031. |
| What holds it back | The memo never tells approvers that user licences for the newer Windows version may be needed, a possible extra cost its own workbook notes. | The memo never tells approvers that user licences for the new Windows version are unsettled and could add cost, though the workbook records it. | The memo never warns approvers that Windows Server 2025 may need new user licences, a possible extra cost recorded only in the workbook. |
| Why this grade | The recommendation, costs and year-by-year shortfalls are right, traceable and readable for non-technical approvers in three pages. The omitted Windows licence question and an understated storage peak are real gaps, but neither changes the decision. | The choice, costs and test results hold up, the workbook is live and sourced, and the support-date trap in the quote is caught. The omitted licence question and one understated peak do not change the decision. | The recommendation, costs and year-by-year shortfalls are sound, in plain language, and backed by a live workbook. The purchase order section is ready to use. The missed licence warning and one misdescribed peak do not change the decision. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The recommendation, costs, test results and order terms agree with the supplied papers. The understated storage peak and loose wording on upfront price change no result, because the chosen system has over twenty times the capacity needed.
- **Nothing** (the middle answer). The recommendation, costs, test results and order terms agree with the source files. The understated peak, loose "lowest price" wording and fixed heading are small slips; correcting them would not change what is bought or why.
- **Nothing**. The recommendation, costs, test results and order terms agree with the source papers and each other. The understated storage peak, loose "lowest price" line and fixed heading change neither the choice, the order nor the spending.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **20 minutes**. Make the workbook take the storage peak from the whole week, relabel it as overnight, then correct the three figures and wording in the memo and its check sheet.
- **20 minutes** (counts). Make the workbook take the peak from the whole week, relabel it, and correct the memo's peak, percentage and 2031 figures, its "busiest moment" wording and the check sheet.
- **25 minutes**. Make the workbook's peak formula search the whole week, confirm the 2031 figure and its check rows update, then correct the memo's three numbers and say the peak came overnight.

### Confirmed mistakes

Mistakes that matter:

1. The memo says the old storage peaked at 12,618 reads and writes a second, 85% of its limit. That covers only two afternoon hours. The week's true peak, overnight, was about 14,315, or 96%, which makes the 2031 need about 24,060, not 21,209. *(fact or figure)*

Slips that would do no harm:

1. The memo lists "the lowest price up front" as something given up and compares option C only with A. Its own cost table shows D is cheapest up front, at \$14,500 against A's \$133,660. *(fact or figure)*
2. The workbook's summary heading "Results at harvest 2031 load" is typed text. If the finance chief changes the target harvest, as the workbook allows, the table shows another year's results under a 2031 heading. *(layout or craft)*

The verdict: The recommendation to buy option C is sound, and its costs, test results, order terms and dates match the source papers. The main flaw is that the memo understates how close the old storage runs to its limit: 96% at its peak, not 85%.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It reaches the right, affordable choice and spells out exactly what to order, what to decline and which contract term to change. | Picks the right option and gives an order-ready purchase section that catches the support-start gap and the standby-license risk, all traceable to live formulas. | It gives a clear, correct buying decision with exact order lines, the support-date contract fix and the licence risk, backed by a live, sourced workbook. |
| What holds it back | It calls a two-hour afternoon reading the storage's busiest moment, so today's peak and the 2031 storage need are both understated. | It calls a two-hour afternoon figure the storage unit's busiest moment, missing the higher overnight peak and so understating the 2031 storage need. | It calls an afternoon figure the storage's busiest moment, missing the higher overnight peak and so understating the 2031 storage need. |
| Why this grade | The recommendation, costs and pass/fail results hold up, and it catches licensing, support-date and capacity traps many would miss. The understated storage peak needs correcting but changes no decision, since the chosen system has vast spare capacity. | The recommendation, costs, failure years and order terms are right and easy for non-technical readers. The understated storage peak needs correcting, but the chosen servers have many times that capacity, so no decision changes. | The recommendation, costs, failure years and order terms are right and easy for non-technical executives to follow. The understated storage peak needs correcting, but the chosen system has vast spare capacity, so no decision changes. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Load growth: 1.07^6 x 1.12 = 1.6808, 8,009 tickets; 10.34 TB in January 2032. Matches the work.
- R1 to R4 re-interpolated from the good replay runs only, for every option and harvest. All table figures, pass/fail results and first-short harvests match (A 2030 on processor and 2031 on nightly run, B 2027, D 2028, C none).
- R6 free space recalculated with GB converted to TB: A 33%, B 8%, C 33%, D 26%. Matches.
- Five-year costs rebuilt from the quotes and equipment sheet: A \$228,051, B \$402,311, C \$196,513, D \$572,133. All match.
- Purchase order lines, OPT-1 and OPT-2 amounts, \$180,260 case, support end 30 October 2031 and \$735 gap checked against quote HL-10927. Correct.
- Dates and weekdays checked: seven-week delivery gives 30 October or 18 November; 12-13 December and 9-10 January are weekends; freeze and cutover limits respected. Correct.
- Perfmon (2,016 rows) and nightly-run data in the workbook compared cell by cell with inputs, and the copied replay runs read against the source. No differences; 27 of 54 nights late confirmed.
- Workbook recalculated with 14 changed-input cases (growth, target year, finish time, OPT-2, capital limit and others). Live results respond correctly; errors appear only for target year 2032, which is outside the stated 2027-2031 range.
- Storage peak recalculated over the whole perfmon week. The memo's 'busiest moment' is not the week's peak.
- Memo page images checked: three pages, readable, shading matches the failures.

Inspector 2:

- Recomputed load growth: 1.07^6 x 1.12 = 1.681, 8,009 tickets. Matches.
- Recomputed averages of the good replay runs (voids excluded) and interpolated R1 to R4 for all four options at 2031 load. All match the memo and workbook.
- Recomputed the first harvest each option falls short: A 2030 on processor and 2031 on the nightly run, B 2027, D 2028. Matches.
- Recomputed storage to 31 January 2032: 9,630 GB, or 10.34 TB, with free space of 33/8/33/26%. Matches. Option A's 3:1 compression claim is correctly rejected because the databases are encrypted.
- Rebuilt the five-year costs: A \$228,051, B \$402,311, C \$196,513, D \$572,133. All match.
- Checked quote numbers, lines, options, terms and validity dates against the four PDFs. All correct.
- Checked delivery, support-end and weekend dates. All correct.
- Compared the perfmon, replay and nightly data sheets with the source files. No differences; 27 of 54 nights were late, as stated.
- Recalculated the workbook in LibreOffice with 12 changed-input scenarios. No formula errors, and results and Memo check flags respond. One Summary heading does not update.
- Checked the peak storage rate in the memo against the full week of perfmon data. The memo's 'busiest moment' is not the peak.
- Viewed all three memo pages and the Summary page image. The memo is within the four-page limit, readable, and has every section asked for.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Recommendation: Option C, Harborlight quote HL-10927, \$148,700 before tax. It is the only option that meets R1 to R6 at harvest 2031 load, it is within the \$165,000 capital limit, and it has the lowest five-year cost.
   - The work **agrees**
2. Current bottleneck is storage latency, not CPU. On 17 Oct 2025, 14:00-16:00: CPU about 41%, data reads about 20 ms, log writes about 8.6 ms, about 11,300 IOPS against a measured array ceiling of 14,900. PAGEIOLATCH plus WRITELOG are about 77% of wait time. 27 of 54 harvest nights ran past 04:30; the worst was 440 minutes.
   - The work **agrees**
3. Harvest 2031 load factor = 1.07^6 x 1.12 = 1.681 times October 2025. By harvest: 2026 1.070, 2027 1.282, 2028 1.372, 2029 1.468, 2030 1.571, 2031 1.681. The 1.75 replay slightly overstates it; interpolating between 1.0 and 1.75 gives the same overall pass/fail per requirement (only D's p99 sits on the 2.0 s line, about 1.98 s interpolated and 2.02 s at 1.75, and D fails R1 on p95 either way).
   - The work **agrees**
4. Results at 1.681 (interpolated, good runs only): A save p95 0.81 s, nightly 312 min, CPU 77%. B 1.93 s, 414 min, log write 15.4 ms, CPU 51%. C 0.45 s, 191 min, log write 0.7 ms, CPU 42%. D 1.12 s, 262 min, CPU 57%. Limits are 1.0 s, 300 min, 2 ms and 70%. Runs A-05 and D-02 are void and excluded.
   - The work **agrees**
5. Why the others fail: A fails CPU from harvest 2030 and the nightly run in 2031, and has no second server (5 h 40 min restore against 60 min). B fails ticket save time already at today's load because log and tempdb stay on the old array, and also fails nightly run, log latency, recovery and free space. D passes through harvest 2027 and exceeds 1.0 s p95 from harvest 2028, because each save makes 38 round trips at 11 ms.
   - The work **agrees**
6. Five-year cost, 1 Feb 2027 to 31 Jan 2032: A about \$228,100 (133,660 quote + 39,440 SA + 6,450 server maintenance + 38,500 server replacement + 10,001 power). B about \$402,300 (155,524 + 151,240 Enterprise SA + 79,267 array maintenance for 58 months + 16,280 power). C about \$196,500 (148,700 + 39,440 SA + 8,373 power). D about \$572,100 (14,500 + 519,233 instance fees with 3% annual rise + 38,400 circuit).
   - The work **agrees**
7. Database size on 31 Jan 2032 = 4,610 x 1.12^5.5 x 1.12 = about 9,630 GB (1,024-based), or 10.3 TB decimal. Free space: A 33% on usable (not 'effective') capacity, B 8% (fails 20%), C 33%, D 26%.
   - The work **agrees**
8. Purchase order for C: take lines 1 to 4. Decline OPT-1 (\$10,320), since SQL Server 2022 Standard caps the buffer pool at 128 GB and 192 GB is enough. Decline OPT-2 (\$31,560), since active Software Assurance covers a passive failover node and the 16 licensed cores match one node. Ask for support to start at installation or acceptance, not shipment, because five years from a November 2026 shipment ends before 31 Jan 2032. Order by 30 Sep 2026, deliver about 18 Nov, cut over between 5 Dec 2026 and 31 Jan 2027.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
