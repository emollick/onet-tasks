# Validate ATM demand data for schedule re-plan

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Operations Research Analysts](../README.md) › everyday assignment for O\*NET task 7382

> **O\*NET task:** Define data requirements, and gather and validate information, applying judgment and statistical tests.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Check six months of ATM withdrawal data against machine counters, test it statistically, and produce planning inputs plus a one-page monthly data request. |
|:---|:---|
| Employer (invented) | Calloway Armored Services, Inc. (armored transport and ATM cash management, about 11,000 employees), Miami, FL |
| To hand over | Excel workbook of validated demand inputs and one-page Word data request |
| Time a person needs from scratch | **28 hours** (three estimates: 22, 28, 28) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 14 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Nadia Whitfield, ATM Channel Manager, Coral Bight Federal Credit Union  
> **To:** Ethan Papadakis <ethan.papadakis@callowayarmored.com>  
> **Cc:** Stephen OBrien <stephen.obrien@callowayarmored.com>  
> **Date:** Tuesday, September 8, 2026, 4:52 PM  
> **Subject:** ATM data for the Q4 re-plan (finally!)
>
> Hi Ethan,
>
> Hope the long weekend was good. Ours was mostly rain and my brother-in-law's grill.
>
> So, the Q4 cash schedule. Amber says nothing goes into LoadPlan until the demand inputs are done and we've signed off, so here's everything: our daily dispense file for March through August, all the machines, plus our ATM list. Stephen already added your load log and the service tickets, and your spec and blank template are in there too.
>
> Could you go through it, check it properly, and send me back the filled-in template as one Excel file? That's the numbers for every live ATM, the day-by-day history with what you used or left out and why, and the test results. Robert Reynolds in our settlement group signs for us. He'll want to see where our file and your counters don't agree, terminal by terminal and with dates, so put that in the workbook somewhere too.
>
> Oh, and the other thing! Maria Hart in our IT wants to automate this so I'm not exporting it by hand every quarter. Can you do her a one-page Word doc saying exactly what we should send each month? Fields, formats, what each one means, the checks to run before it goes out. She doesn't know ATMs, but she's very literal and will build whatever you write, so base it on what you run into this time.
>
> Friday the 18th would be great. The new schedule starts October 5 and Robert's out the last week of September.
>
> Thanks so much, you're a lifesaver.
>
> Nadia

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CBFCU\_ATM\_list.xlsx](inputs/CBFCU_ATM_list.xlsx) · Excel workbook, 7 KB
- [CBFCU\_daily\_dispense\_2026-03\_to\_08.csv](inputs/CBFCU_daily_dispense_2026-03_to_08.csv) · CSV table, 114 KB
- [Calloway\_load\_log\_CBFCU.xlsx](inputs/Calloway_load_log_CBFCU.xlsx) · Excel workbook, 53 KB
- [Calloway\_service\_tickets\_CBFCU.csv](inputs/Calloway_service_tickets_CBFCU.csv) · CSV table, 13 KB
- [LoadPlan\_input\_template.xlsx](inputs/LoadPlan_input_template.xlsx) · Excel workbook, 6 KB
- [NO-114\_LoadPlan\_demand\_input\_spec.pdf](inputs/NO-114_LoadPlan_demand_input_spec.pdf) · PDF, 6 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [CBFCU\_LoadPlan\_inputs\_2026Q4.xlsx](output/CBFCU_LoadPlan_inputs_2026Q4.xlsx) · Excel workbook, 194 KB
- [CBFCU\_monthly\_ATM\_data\_spec.docx](output/CBFCU_monthly_ATM_data_spec.docx) · Word document, 39 KB

CBFCU\_monthly\_ATM\_data\_spec.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="CBFCU_monthly_ATM_data_spec.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Hi Nadia,
>
> The filled-in template and Maria's one-page Word doc are ready. All 16 live ATMs have numbers: 14 are accepted and 2 are provisional. Nothing goes into LoadPlan until Robert signs.
>
> **For Robert (RECON tab)**  
> Once I fixed two file errors, your file matched our counters to the dollar in 674 of 681 settlement periods. June 14 and 15 had been sent twice, and the two drive-ups (Hialeah and Kendall) came through in cents from April 1 to 12. Two differences are still open:
> - **CB0102 Flagler Street, July 6 to 26:** your file is **\$26,280 below our counter**. The vault counts back up the counter, and the file looks like it is missing withdrawals. I left those days out.
> - **CB0112 Tamiami General, June 3 to 9:** there are no rows in your file. Our counter shows \$14,820.
>
> **Changes in demand**
> - **CB0109 North Miami** dropped about 26% from May 18 and stayed down. I used the lower level.
> - **CB0111 Sabor Fresco** rose about 43% from June 22, when the store pulled its own ATM. It is provisional because there are only 64 usable days since then.
> - **CB0116 Cutler Bay** is provisional because it only opened July 14.
>
> **Questions for you** (the SIGNOFF tab has space for answers)
> 1. Which withdrawals are missing at CB0102, and were they posted to member accounts?
> 2. Do you know why North Miami dropped, and will it last? If demand comes back in Q4, our number is too low.
> 3. Can you re-send the missing week for CB0112?
> 4. Can the processor split three pairs of days where one shows \$0 and the next shows both? They are CB0106 April 25–26, CB0109 June 27–28 and CB0115 August 11–12.
> 5. Was anything going on during 11 unusually busy days, such as June 12 and 27 at Homestead? I kept them in; the dates are in TESTS, section 5.
>
> Only an answer to question 2 is likely to change the numbers much. Robert can sign with the others open. Since he's out the last week of September, please get it to him before then.
>
> **Maria's doc**  
> Two things need settling before she builds: which settlement report Robert wants the file checked against, and where the files should be sent. The "5th business day" deadline is my suggestion, so change it if it doesn't suit you.
>
> **Stephen:** on four nights a machine had \$200 or less left at midnight, with no cash-out ticket. Could you check whether any ran empty before the crew arrived? The dates are in TESTS, section 7, and the effect on the numbers is tiny.
>
> Thanks,  
> Ethan
>
> Files are in /work/output:
> - CBFCU_LoadPlan_inputs_2026Q4.xlsx
> - CBFCU_monthly_ATM_data_spec.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | 4 minutes | 1 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The cash figures recompute correctly, and disagreements with the machine counters are listed by terminal and date. The loose cents instruction is caught by the re-check it orders, and the wrong payday remark changes no number.
- **Nothing** (the middle answer). The planning figures match the source files when recalculated, and the differences are listed by machine and date. The loose cents wording is caught by the guide's own re-check, and the wrong payday remark changes no number.
- **Nothing**. Recalculating every machine's main figures gave the same numbers, and left-out days are explained. The loose cents instruction is caught by the repeat checks it orders; the wrong payday remark changes nothing.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **4 minutes**. In the guide's check 4, reword the fix to say: divide WD\_AMT by 100 only on the rows that fail, leave all others unchanged, then rerun all checks.
- **4 minutes** (counts). In the guide's dollars-not-cents check, reword the fix to divide by 100 only the amounts on rows that fail, leaving passing rows unchanged, and confirm it still fits one page.
- **5 minutes**. In check 4 of the monthly data guide, change the instruction to divide by 100 only the rows that fail the check, leaving correct dollar rows untouched, then rerun all checks.

**Confirmed mistakes**

Mistakes that matter:

1. The monthly data guide says that if a processor sent cents, divide "its amounts" by 100. In April only the first 12 days were in cents, so a literal reader would also shrink correct dollar rows. It should say to divide only the rows that fail. *(reasoning or advice)*

Slips that would do no harm:

1. The unusual-days list says the hospital ATM's busy May 1 was a payday "already allowed for". No allowance was made, because the tests found no payday effect at that machine. The remark is wrong, but keeping the day and all the figures are unaffected. *(fact or figure)*

The verdict: The workbook is accurate and thorough: every ATM's figures recompute from the source files, and disagreements with the machine counters are clearly dated. The one-page data guide is clear, but its fix for amounts sent in cents could corrupt good rows if followed literally.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It finds every fault in the bank's file, ties all other periods to the counters to the dollar, and shows a traceable reason for each excluded day. | It found every data fault, proved the corrections against the machine counters to the dollar, and isolated the two gaps still needing answers. | It finds every data fault, ties all 681 settlement periods to the machine counters, and gives a reason for each day left out. |
| What holds it back | The data guide tells a very literal reader to divide the processor's amounts by 100, without limiting that to the rows that failed. | The guide's cents fix says to divide the processor's amounts by 100, which a literal reader could apply to correct dollar rows. | The monthly guide's cents fix could make a literal programmer divide correct dollar rows by 100 as well. |
| Why this grade | The numbers follow the specification and recompute correctly, and the settlement signer gets dated differences and clear questions. The one loose instruction in the guide would be caught when the checks are rerun, as it requires. | The demand figures I recomputed hold up, every left-out day has a reason, and the signer gets dated differences and clear questions. The loose cents instruction needs one edit, and rerunning the checks would expose any misuse. | The demand figures I recalculated all matched, the disagreements are laid out by machine and date for the signer, and the guide fits one page. Its loose cents instruction would be caught by the guide's own re-check. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated the main figures for all 16 machines from the raw files and they match. Disagreements are listed with dates, and open questions are clearly flagged. The one wrong remark, about May 1, changes no number or decision.
- **Nothing** (counts). I recalculated the main figures for all 16 machines from the daily history and they matched. Excluded days are justified, mismatches are listed by date, and the Word guide is clear. The one wrong remark changes no number or decision.
- **Nothing**. All 16 machines' figures match a fresh recalculation, the disagreements with the counters are listed by machine and date, and the one-page guide is usable. The one wrong remark about May 1 changes no number or decision.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The test results say the unusually busy May 1 at the hospital ATM (CB0112) was a payday "already allowed for". No allowance was made, because that ATM showed no payday effect. Keeping the day is still right and no figures change. *(fact or figure)*

The verdict: The demand figures, day-by-day exclusions and counter comparison all hold up when recalculated from the source files, and the one-page data guide is clear and built on the problems found. The only fault is one inaccurate explanatory note, which changes no numbers.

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
| What it does best | It finds every fault in the bank's file, matches it to the machine counters by terminal and date, and follows the written specification exactly. | It finds every planted data fault, reconciles the file to the counters to the dollar, and delivers correct, traceable demand inputs for all 16 live ATMs. | It catches every trap in the data and reconciles the file to the counters period by period, with two dated open items for Robert. |
| What holds it back | The one-page guide for the IT colleague is tightly packed, and one busy payday is wrongly described as already allowed for. | The one-page Word spec is very dense, and one test note wrongly says a hospital payday was already allowed for. | The Word spec is packed tightly onto one page, and the tests tab is dense for a non-statistician signing off. |
| Why this grade | All 16 machines have sound numbers, every excluded day has a reason, and the two unexplained differences are clearly set out for sign-off. Most professionals would miss at least one hidden data fault or test rule. | Recalculated average demand matched for all 16 machines, disagreements are listed by terminal and date for the signer, and the open questions are the right ones. Most professionals would miss or muddle something; the only slip changes nothing. | Every live machine has sound numbers that follow the written rules, each excluded day has a reason, and the mismatches are dated. The one slip is a harmless remark. Most professionals would miss something here. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all 16 TERMINAL\_PARAMS rows from the raw files with separate code: N\_CLEAN, MEAN\_DD, the seven indices, PAYDAY\_F, RESID\_CV, RESID\_DIST, R95 and STATUS all match exactly; AC\_FLAG agrees with my Ljung-Box run
- Checked DAILY\_HISTORY: 2,809 rows, every amount matches the dispense file, the 7 missing CB0112 days are left blank, the cents rows are converted, and the 6/14-15 repeats are counted once
- Recalculated downtime from the service tickets (more than 10% of open hours, or ran empty): the CEN days match exactly, with none missed and none extra
- Checked holidays, payday dates, code priority and wrong-date pairs: all follow NO-114
- Reconciled all 681 settlement periods against the load log: 674 agree to the dollar and 7 stay open (CB0102 -\$26,280, CB0112 -\$14,820); RECON and RECON\_PERIODS match
- Re-ran the Pettitt, Kruskal-Wallis, Mann-Whitney, Shapiro-Wilk, Ljung-Box and robust-z tests: same statistics or very close, and the same decisions, including level changes at CB0109 on 5/18 and CB0111 on 6/22
- Checked the claims in the notes and message (26% drop, 43% rise, 8 cash-outs at CB0107, 11 busy days, dates when status A could be reached, near-empty nights): they hold
- Checked Maria's Word doc: one page, field order and examples are consistent, and the March to August failures and the 68 to 128 average range match the data
- Looked at the rendered TESTS, RECON, SIGNOFF and Word pages: readable, with no formula errors or cut-off text

Inspector 2:

- Rebuilt all 681 settlement periods from the load log. Counter and corrected-file totals match RECON\_PERIODS to the dollar, and only 7 periods stay open (six at CB0102 totalling -\$26,280, one at CB0112 of \$14,820).
- Found the duplicates (June 14 and 15, 15 ATMs), the cents rows (CB0104 and CB0105, April 1 to 12), the missing CB0112 week and the three \$0/double-day pairs independently. All match the work.
- Recoded all 2,809 site-days from tickets, holidays, reconciliation and level changes under NO-114. No differences in USE or REASON.
- Recomputed N\_CLEAN, MEAN\_DD, weekday indices, PAYDAY\_F, RESID\_CV, RESID\_DIST and R95 for all 16 terminals. Every value matches.
- Reran the Kruskal-Wallis, Mann-Whitney, Shapiro-Wilk, Ljung-Box and Pettitt tests and the robust-z screen. Statistics and decisions agree, with level changes only at CB0109 (5/18) and CB0111 (6/22).
- Checked payday dates, STATUS rules, the 'could reach A' dates, cash-out counts, near-empty nights and the MEAN\_DD sensitivities. All correct.
- Checked workbook formulas and cached values. No errors, and the TERMINAL\_PARAMS and DAILY\_HISTORY columns match the template.
- Read the Word spec against the data. It is one page, the sample rows have the right number of fields, and the stated ranges (68 to 128, near 9,000) and past failures are correct.
- Checked the figures and dates in the message against the workbook and inputs. They agree.
- Looked at rendered pages of the parameter, test, reconciliation and sign-off tabs and the Word doc. Nothing is clipped or unreadable.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Extract defects: 2,832 rows as received. 30 are exact repeats (June 14 and 15 sent twice for all 15 terminals then live). CB0104 and CB0105 amounts for April 1-12 (24 rows) are in cents after the move to processor EPW; dividing by 100 makes them agree with the counters. CB0112 has no rows for June 3-9 (7 days; the counter shows \$14,820 dispensed). DAILY\_HISTORY should have 2,809 rows: 15 sites x 184 days plus 49 days for CB0116.
   - The work **agrees**
2. Reconciliation: 681 settlement periods. After removing repeats and fixing units, 7 are out of tolerance: the CB0112 missing week, and six consecutive CB0102 (Flagler) periods July 6-26 where host is \$26,280 below the counter (\$120,560 against \$146,840, about 18% short). The files give no cause, so those 21 days are excluded as REC and referred to Robert Reynolds.
   - The work **agrees**
3. Wrong-day postings: zero followed by a double day with no outage ticket, period total agreeing with the counter: CB0106 April 25-26, CB0109 June 27-28, CB0115 August 11-12. Both days of each pair are excluded (6 SPL days).
   - The work **agrees**
4. Day counts by reason using the spec's precedence: MIS 7, SPL 6, REC 21, CEN 62, HOL 58, EVT 1, LVL 185; 2,469 of 2,809 days used. The event is the March 15 street festival at CB0108, confirmed by the counter. CB0103 Sundays are true closed-site zeros, kept with index 0.
   - The work **agrees**
5. Level changes: only two pass both tests. CB0109 fell about 26% from about May 18, with no note in any file; CB0111 rose about 43% from June 22, when the store removed its own ATM. Only later history is used, which leaves CB0111 provisional. CB0114 and CB0131 show no break at the swap and are pooled under CB0131.
   - The work **agrees**
6. Effects: payday significant after Holm at CB0104, 0105, 0107, 0108, 0111, 0113 and 0131 only. Weekday effect significant everywhere except CB0112 (Kruskal-Wallis p about 0.5), whose indices are all 1.00. Serial correlation flagged only at CB0115 (lag-1 about 0.45). Provisional: CB0111 and CB0116; all others accept; none rejected.
   - The work **agrees**
7. Parameters (MEAN\_DD within about 2% is fine; payday factor, CV and a near-margin shape can move slightly with method; L/N by Shapiro-Wilk): CB0101 n=179, mean \$9,391, payday 1.00, CV 0.141, shape N, R95 1.23, status A; CB0102 n=157, mean \$7,185, payday 1.00, CV 0.132, shape N, R95 1.19, status A; CB0103 n=179, mean \$4,046, payday 1.00, CV 0.175, shape N, R95 1.29, status A; CB0104 n=172, mean \$8,643, payday 1.24, CV 0.163, shape L, R95 1.29, status A; CB0105 n=178, mean \$7,788, payday 1.25, CV 0.157, shape N, R95 1.24, status A; CB0106 n=176, mean \$3,605, payday 1.00, CV 0.225, shape L, R95 1.43, status A; CB0107 n=164, mean \$7,002, payday 1.26, CV 0.202, shape L, R95 1.34, status A; CB0108 n=177, mean \$6,200, payday 1.19, CV 0.162, shape N, R95 1.28, status A; CB0109 n=100, mean \$4,116, payday 1.00, CV 0.159, shape N, R95 1.27, status A; CB0110 n=178, mean \$3,929, payday 1.00, CV 0.225, shape L, R95 1.39, status A; CB0111 n=64, mean \$6,284, payday 1.28, CV 0.155, shape N, R95 1.25, status P; CB0112 n=172, mean \$2,750, payday 1.00, CV 0.258, shape L, R95 1.48, status A; CB0113 n=175, mean \$2,411, payday 1.23, CV 0.234, shape L, R95 1.43, status A; CB0115 n=177, mean \$8,414, payday 1.00, CV 0.171, shape N, R95 1.27, status A; CB0116 n=48, mean \$3,588, payday 1.00, CV 0.134, shape N, R95 1.20, status P; CB0131 n=173, mean \$3,345, payday 1.23, CV 0.182, shape N, R95 1.29, status A.
   - The work **agrees**
8. Weekday indices, Sun/Mon/Tue/Wed/Thu/Fri/Sat (within about 0.03): CB0101 0.82/0.95/0.88/0.87/0.99/1.31/1.18; CB0102 0.78/0.94/0.91/0.86/1.05/1.28/1.18; CB0103 0.00/1.24/1.00/1.03/1.14/1.60/1.00; CB0104 0.70/1.01/0.89/0.91/1.03/1.30/1.17; CB0105 0.72/1.01/0.89/0.90/1.00/1.32/1.15; CB0106 0.84/0.91/0.86/0.92/0.94/1.36/1.17; CB0107 0.71/1.04/0.87/0.86/1.09/1.37/1.07; CB0108 0.77/1.01/0.84/0.91/1.05/1.26/1.17; CB0109 0.82/0.91/0.84/0.88/1.03/1.27/1.25; CB0110 0.38/1.10/1.09/1.22/1.28/1.35/0.59; CB0111 0.98/0.77/0.79/0.94/1.03/1.15/1.34; CB0112 1.00/1.00/1.00/1.00/1.00/1.00/1.00; CB0113 0.29/1.02/1.07/1.32/1.18/1.52/0.61; CB0115 1.04/0.80/0.76/0.80/0.91/1.31/1.38; CB0116 0.75/0.99/0.84/0.86/1.05/1.31/1.20; CB0131 0.29/1.11/1.07/1.18/1.24/1.51/0.58. The monthly data request should come from the problems found: dollar units, one row per terminal-date, zero distinguished from missing, business date as well as posting date, processor/network coverage, resend marking, row and dollar control totals, hours and closures, terminal changes and planned events.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
