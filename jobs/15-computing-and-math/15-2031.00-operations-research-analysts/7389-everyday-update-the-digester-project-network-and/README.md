# Update the digester project network and recovery plan

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Operations Research Analysts](../README.md) › everyday assignment for O\*NET task 7389

> **O\*NET task:** Develop and apply time and cost networks to plan, control, and review large projects.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Update a biogas plant's construction network and earned value for July, then find the cheapest way to pull the finish back to the contract date. |
|:---|:---|
| Employer (invented) | Salmon Tract Renewable Gas, LLC, Twin Falls, ID |
| To hand over | Excel workbook and one-page PDF bar chart |
| Time a person needs from scratch | **14 hours** (three estimates: 14, 14, 15) |
| Left for a person after the AI | **20 minutes**, so 97.6% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 20 minutes, 20 minutes, 20 minutes) |
| Mistakes that matter | **1**, and 1 harmless slip |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#deep-creek-2504**  
> Wednesday, August 5, 2026
>
> **Rosemary Yang** 11:52 AM  
> Priya, between calls so quick. Need the July update on Deep Creek. Vincent Watson (lender's engineer) is here Friday at 10 and goes through it line by line.
>
> **Rosemary Yang** 11:54 AM  
> Homer's field status, Emily's July job cost and PCA-04 are all in the folder with baseline Rev 2. PCA-04 is signed, so put it in the network and the budget. Same rules as always, see the control basis. Your June summary is in there too.
>
> **Homer Flores** 11:58 AM  
> fyi the switchgear got worse since June. Prices for buying time back are in my sheet, good till the 21st
>
> **Rosemary Yang** 12:03 PM  
> Right, and that's the other half. If we're past 1/29 I need the cheapest mix of Homer's prices that gets COD back to 1/29. The gas buyer can walk after that date, so it isn't moving. Show me which activities, how many days each, the cost, and the new dates. Also what it does to total cost and whether contingency covers it.
>
> **Rosemary Yang** 12:05 PM  
> Two files please:
> 1. Excel workbook. Updated network with every activity (dates, float, critical or not), earned value and EAC by account, the planned / earned / actual curve by month, and the recovery plan.
> 2. One-page PDF bar chart, 11x17, current forecast against baseline with the critical path marked. That's where we stand today, not the recovery version. It goes on the wall for Vincent.
>
> **Rosemary Yang** 12:06 PM  
> Put forecast COD, days late and EAC at the top of the workbook so I can find them while he's talking. Thursday end of day. Walking into the county meeting now
>
> **Emily Mejia** 12:20 PM  
> July is closed, nothing else is coming in on the cost side.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2504\_Acceleration\_Prices.docx](inputs/2504_Acceleration_Prices.docx) · Word document, 37 KB
- [2504\_Baseline\_Schedule\_Rev2.xlsx](inputs/2504_Baseline_Schedule_Rev2.xlsx) · Excel workbook, 13 KB
- [2504\_Field\_Status\_2026-07-31.xlsx](inputs/2504_Field_Status_2026-07-31.xlsx) · Excel workbook, 10 KB
- [2504\_Job\_Cost\_thru\_2026-07-31.xlsx](inputs/2504_Job_Cost_thru_2026-07-31.xlsx) · Excel workbook, 14 KB
- [2504\_Monthly\_Summary\_2026-06-30.pdf](inputs/2504_Monthly_Summary_2026-06-30.pdf) · PDF, 4 KB
- [2504\_PCA-04\_Condensate\_Vault.pdf](inputs/2504_PCA-04_Condensate_Vault.pdf) · PDF, 4 KB
- [2504\_Schedule\_Cost\_Control\_Basis.docx](inputs/2504_Schedule_Cost_Control_Basis.docx) · Word document, 38 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [2504\_Bar\_Chart\_2026-07-31.pdf](output/2504_Bar_Chart_2026-07-31.pdf) · PDF, 52 KB
- [2504\_July\_Update\_2026-07-31.xlsx](output/2504_July_Update_2026-07-31.xlsx) · Excel workbook, 86 KB

2504\_Bar\_Chart\_2026-07-31.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="2504_Bar_Chart_2026-07-31.pdf, page 1" width="420"></a>

Covering note. The graders had it too.

> The July workbook and the wall chart are ready. The job is past 1/29, so the workbook includes a recovery plan that gets commercial operation (COD) back to that date.
>
> **Where we stand (data date 7/31)**
>
> | | July | June |
> |---|---|---|
> | Forecast COD | 2/17/27 | 2/2/27 |
> | Working days past 1/29 | 13 | 2 |
> | EAC | \$17,685,674 | \$17,511,919 |
> | Over budget | \$463,874 | \$368,319 |
> | Contingency left after the overrun | \$68,926 | \$242,681 |
>
> The switchgear drives COD, with delivery now 10/16. PCA-04 is in the network and the budget, and it is not critical.
>
> **Cheapest way back to 1/29: \$62,850**
>
> | Activity | Days off | Cost | New finish | Was |
> |---|---|---|---|---|
> | P2220 switchgear | 7 work | \$26,950 | 10/7 | 10/16 |
> | P2040 skid freight | 1 calendar | \$950 | 10/25 | 10/26 |
> | E8040 field wiring | 6 work | \$27,600 | 12/10 | 12/31 |
> | X9540 Digester 2 seed sludge | 3 calendar | \$7,350 | 1/24 | 1/27 |
>
> - **Total cost:** It rises only \$6,950, to \$17,692,624, because finishing 13 days sooner saves \$55,900 of general conditions.
> - **Contingency:** It covers the plan, with \$61,976 left. If none of the general conditions saving shows up, \$6,076 is left.
>
> **Before Friday**
> - **No spare days:** The plan lands exactly on 1/29. The switchgear, the skid and Digester 2 all go to zero float. One day of margin costs another \$11,550.
> - **Digester 2 is late too:** Even with the switchgear fixed, it would hold COD to 2/3. That is why the seed sludge is in the mix.
> - **Water for the Digester 2 leak test:** The test now runs 10/9 to 10/18, but Homer's note has canal water only through September. No mix of his prices pulls the test back into September, so ask him what the October source is.
> - **Concrete:** It is \$302,365 of the overrun. July ran worse than the job to date, and at that rate the EAC rises about another \$30,000.
> - **Deadline:** Homer's prices lapse 8/21, so all four have to be ordered or optioned by then.
>
> **One judgment call:** Homer counts remaining days from Monday 8/3, so I ended the Digester 1 cure on 8/16. Counting the weekend, it ends 8/14. COD and the recovery plan are the same either way.
>
> Vincent can trace every date in the workbook. If you change the days bought on the Recovery tab, COD and cost update. The table there of what each COD costs is fixed.
>
> Files are in /work/output:
> - 2504_July_Update_2026-07-31.xlsx
> - 2504_Bar_Chart_2026-07-31.pdf

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 20 minutes | 1 | 1 |
| Without it | 20 minutes | 1 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. I recalculated the forecast dates and the cheapest recovery mix from the source files, and both match. The mistaken remark about the cheapest backup is a side note that leaves the dates, costs and recommended purchases unchanged.
- **Nothing** (the middle answer). I recalculated the forecast dates and the cheapest recovery mix, and both match. Costs follow the agreed rules and the chart is ready to hang. The one weak backup tip doesn't affect the plan, its cost or dates.
- **Nothing**. I recalculated the forecast dates, the cheapest recovery plan and key costs, and they match. The questionable side note about which backup price to hold does not change the plan, its cost or Friday's answers.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **20 minutes**. Test switchgear and skid delays in the recovery model, then rewrite both reserve notes to hold unused freight days (\$950) and switchgear days (\$3,850) first, loop checks after.
- **20 minutes** (counts). Test small delivery slips in the recovery network, then rewrite both recovery-tab notes to hold unused freight and switchgear prices past August 21, with loop checks only as backup.
- **20 minutes**. Test small delivery slips in the recovery model, then rewrite the reserve advice and loop-check note: hold the three unused freight and three switchgear days first, loop checks after.

**Confirmed mistakes**

Mistakes that matter:

1. The recovery tab calls loop checks at \$5,300 a day the cheapest reserve if the switchgear or gas skid slips. Unused freight days at \$950 and switchgear days at \$3,850 are cheaper, so those are the prices to hold past August 21. *(reasoning or advice)*

The verdict: The forecast finish, cost at completion, wall chart and \$62,850 recovery plan are all correct and easy to find. The one fault is the backup advice, which names loop checks as the cheapest reserve when unused freight and switchgear days cost less.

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
| What it does best | It finds the true cheapest recovery mix, \$62,850 to reach January 29, and catches the second late path through Digester 2. | It finds the true cheapest recovery mix, \$62,850, including the one freight day that makes the seventh switchgear day count, in a live, recalculating workbook. | It finds the true cheapest recovery mix, \$62,850, in a live network whose dates, costs and contingency all tie to the source files. |
| What holds it back | The fallback note names loop checks at \$5,300 a day as cheapest reserve, when unused freight and switchgear days cost less. | The advice on which price to hold in reserve after August 21 names loop checks, when unused freight and switchgear days are cheaper. | The closing advice names the wrong fallback price to hold, overlooking cheaper unused freight and switchgear days. |
| Why this grade | I rebuilt the schedule: the February 17 forecast and the \$62,850 recovery plan both hold. The headline numbers sit on top and the wall chart is ready to hang. The one wrong fallback tip changes none of them. | My own rebuild of the schedule gave the same finish date and confirmed the recovery plan. Costs follow the agreed rules, headline numbers sit on top, and the wall chart is ready. The one error is in side advice. | I rebuilt the schedule independently and got the same finish date and the same cheapest recovery plan. Both files are complete and ready for the lender's engineer. The one confirmed error is a side note about backup prices. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The forecast date, cost estimate, recovery mix and wall chart are right and match the request. The two flaws sit in a side note about fallback options and in a list that only misleads if someone changes the plan.
- **Nothing** (the middle answer). I recalculated the dates and recovery plan and they hold; cost figures follow the agreed rules. The backup suggestion for a late skid is not the cheapest, but it changes nothing in the recommended plan, its cost or the wall chart.
- **Nothing**. The forecast date, days late, cost and cheapest recovery plan all hold up, and the wall chart is clear. The faults are a side note about a possible later slip and a summary list that is right as delivered.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **20 minutes**. Test skid slips in the recovery schedule, then rewrite the two Recovery tab notes to name faster skid freight as first reserve, with its price held and loop checks as backup.
- **20 minutes** (counts). Rewrite the two Recovery tab notes to name faster skid freight as first reserve for a skid slip, loop checks only after its three days, and hold that price too.
- **20 minutes**. Test skid delays in the recovery schedule, then rewrite both Recovery tab notes to name faster freight (\$950 a day, three days left) as first reserve, loop checks after.

### Confirmed mistakes

Mistakes that matter:

1. The recovery tab calls loop checks, at \$5,300 a day, the cheapest reserve if the gas skid slips. Faster skid freight costs \$950 a day with three days unused: a one-day fabrication slip costs \$2,850 to fix, not \$15,900. *(reasoning or advice)*

Slips that would do no harm:

1. The Summary's purchase list is fixed to four activities. If the user buys any other activity on the Recovery tab, the total includes it but the list omits it, and the note still says there are no spare days. Figures as delivered are right. *(does not work)*

The verdict: The forecast date, cost estimate, wall chart and \$62,850 recovery plan are all correct and can be traced line by line. The one misleading point is the backup advice for a skid delay, which names a far dearer option than extra freight days.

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
| What it does best | Finds the cheapest four-item mix back to 1/29, including the hidden skid and Digester 2 limits, in a live workbook that traces every date. | It finds the true cheapest recovery mix, \$62,850, including the one freight day and Digester 2 days that many analysts would miss. | It finds the cheapest mix that restores 1/29, including the hidden skid and Digester 2 constraints, in a live, traceable workbook. |
| What holds it back | Its fallback advice names loop checks at \$5,300 a day as the cheapest reserve, overlooking unused \$950 freight days if the skid slips. | Its fallback advice names loop checks at \$5,300 a day as the cheapest reserve, when unused skid freight days cost only \$950. | Its fallback advice names loop checks as the cheapest reserve if the skid slips, when faster freight costs far less. |
| Why this grade | The dates, costs and cheapest recovery plan hold up, and both files are ready for Friday's line-by-line review. The one real error is in side advice about a future slip, not in the plan itself. | The dates, costs and cheapest recovery plan are right, traceable and easy to find, and the wall chart is ready to hang. The one real error is in side advice about a later slip, not the plan itself. | The dates, costs and recovery plan she asked for are right, easy to find and traceable for the lender's engineer. The one real error is in side advice about a later slip, not in the plan itself. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the network in code from Baseline Rev 2. Every baseline start, finish and float matched the file.
- Ran the July status plus PCA-04. COD is 02/17/27, 13 working days late. All 64 activities match the Network tab on dates, float, baseline and predecessors, except the Digester 1 chain, which is 2 days different because of the cure-count choice the work discloses.
- Recalculated PV, EV, AC, EAC and contingency by account. EAC is \$17,685,674, with \$463,874 over budget and \$68,926 left. All match.
- Compared all 135 job cost transactions with Emily's file. No differences.
- Searched all mixes of Homer's 12 prices. \$62,850 (P2220 x7, P2040 x1, E8040 x6, X9540 x3) is the cheapest way to 01/29/27, and the whole cost-by-COD table matches.
- Recalculated the workbook in LibreOffice with five sets of Recovery inputs. Recovery Network dates and float matched my own network each time.
- Slipped the skid, freight and switchgear by a few days under the recovery plan to test the fallback advice. It fails for the skid.
- Checked the bar chart: one page, 11x17, dates, floats and critical path match the network, and it is readable.

Inspector 2:

- Rebuilt the two-calendar network in code. Baseline Rev 2 starts, finishes and floats came out with no differences.
- Ran the July status with PCA-04, retained logic and the 11/2 power date. COD is 2/17/27, 13 working days past 1/29. Every start, finish, float, critical flag and variance on the Network tab matched.
- Recalculated PV, EV, AC, SPI, CPI and EAC by account from the activity budgets, field percents, job cost detail and commitments. EAC of \$17,685,674, overrun of \$463,874 and \$68,926 of contingency left all matched.
- Recalculated the monthly planned, earned and actual curve. It matched the June history and my own planned values through January 2027.
- Searched the acceleration prices independently. The cheapest mix for 1/29 is \$62,850 (P2220 x7, P2040 x1, E8040 x6, X9540 x3), and the next cheapest costs more. This matched the submission.
- Checked all 18 rows of the 'what each COD costs' table, the 1/15/27 earliest COD and the \$11,550 cost of one day's margin. All are the true minimums.
- Checked the recovery dates, the \$55,900 general conditions saving, the \$6,950 net rise, and the \$61,976 and \$6,076 contingency figures. All were correct.
- Changed the days bought on the Recovery tab (all zero, C4060 only, the 1/28 mix, every maximum) and recalculated in LibreOffice. COD and cost updated correctly each time.
- Tested the 8/14 against 8/16 Digester 1 cure choice. COD and the recovery plan do not change, as the message says.
- Checked the bar chart: 11x17, one page, current forecast against baseline, critical path marked. The dates match the network and it is readable.
- Checked the message's side claims: Digester 2 alone gives 2/3, the leak test runs 10/9 to 10/18, and the July concrete rate adds about \$30,000. All held up.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Forecast COD is 02/17/2027: 13 working days (19 calendar days) past the 01/29/2027 contract date, 15 working days past baseline COD 01/27/2027, and 11 working days worse than June's 02/02/2027. It comes from a forward pass at data date 07/31/26 using remaining durations, two calendars, retained logic, the 11/02 power-service constraint and PCA-04.
   - The work **agrees**
2. Critical (driving) path: P2220 MCC fabrication (to 10/16/26), E8030 (starts 10/19), E8040 (11/09 to 12/31), E8060 (01/04 to 01/15/27), X9550 (01/18 to 02/10), X9560 (02/11 to 02/17), COD. The Digester 2 chain from C4050 has 10 working days of float (14 calendar days on the 7D activities), and P2030 skid fabrication has about 5 to 6. PCA-04 activities are not critical.
   - The work **agrees**
3. Budget at completion with PCA-04 is \$17,221,800 (\$17,143,600 + \$78,200).
   - The work **agrees**
4. At 07/31/26: planned value \$11,074,171, earned value \$9,844,830, actual cost \$10,145,900. SPI 0.89, CPI 0.97, schedule variance -\$1,229,341, cost variance -\$301,070.
   - The work **agrees**
5. EAC by the control basis rules is \$17,685,674, which is \$463,874 over budget. By account: 100 \$851,925; 200 \$1,051,600; 300 \$2,765,165; 400 \$2,805,400; 500 \$4,222,800; 600 \$1,165,539; 700 \$1,610,900; 800 \$1,352,400; 900 \$514,000; 950 \$1,345,945 (actual \$756,845 + 137 working days x \$4,300). Contingency of \$532,800 covers it with about \$68,926 left.
   - The work **agrees**
6. Cheapest recovery to 01/29/2027 costs \$62,850: P2220 7 days (\$26,950), P2040 1 calendar day (\$950), E8040 6 days (\$27,600), X9540 3 calendar days (\$7,350). Taking one day off any of the four lands on 02/01/2027. Found by enumerating all whole-day combinations; the next cheapest mix is \$63,350 (P2220 6, E8040 6, E8060 1, X9540 3).
   - The work **agrees**
7. The recovery needs three paths worked together: after 6 days off P2220 the skid delivery path (P2030, P2040, G6010, then SS+3 to E8040) also drives, and the Digester 2 chain must finish ramp-up by 01/24/2027 rather than 01/27. Shortening E8030 does nothing, because E8040 is tied to its start.
   - The work **agrees**
8. With recovery, general conditions fall by 13 working days x \$4,300 = \$55,900, so EAC becomes \$17,692,624 (net +\$6,950), \$470,824 over budget, leaving about \$61,976 of the \$532,800 contingency. Contingency covers it.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
