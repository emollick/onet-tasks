# Recommend a hosted mobile device testing service

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Software Quality Assurance Analysts and Testers](../README.md) › everyday assignment for O\*NET task 14663

> **O\*NET task:** Evaluate or recommend software for testing or bug tracking.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Evaluate three trialed device testing services for a transit ticketing app against the customer's requirements and recommend which one to buy, at what size and price. |
|:---|:---|
| Employer (invented) | Halsted Fare Systems, Chicago, IL |
| To hand over | Evaluation report (Word) and supporting Excel workbook |
| Time a person needs from scratch | **20 hours** (three estimates: 20, 20, 20) |
| Left for a person after the AI | **20 minutes**, so 98.3% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 20 minutes, 20 minutes, 25 minutes) |
| Mistakes that matter | **1**, and 2 harmless slips |
| The AI worked for | 8 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Beatriz Nunez, Kishwaukee Valley Transit District  
> **To:** Adaeze Moreno, QA Analyst, Halsted Fare Systems <amoreno@halstedfare.com>  
> **Date:** Tuesday, May 12, 2026  
> **Subject:** Task Order 7: which device testing service to buy
>
> Hi Adaeze,
>
> Task Order 7 has money for one year of a hosted device testing service, so the KVT Ride regression suite can run overnight on real phones instead of the bench in your office. Tunde has finished the trials of DevicePier, Handrail and Tapfield, and all three have quoted. Please evaluate them and recommend the one we should buy.
>
> I need two files by Friday, May 22:
>
> 1. An evaluation report in Word, about four pages, addressed to Kevin Drummond, our procurement officer. It goes in the purchase file, and Kevin will write the purchase order from it. He doesn't work with software, so please write it for him. It should give the service, plan, quantities, options and first-year price to order. It should also show how each service did on the mandatory requirements and the points, why you chose the one you did over the others, and anything we need to settle with the provider before we sign.
>
> 2. An Excel workbook with the figures behind the report: rider phone coverage, nightly run time and sessions needed, trial reliability, first-year cost, and points.
>
> Attachment B has the requirements and the points table. The quotes were all requested at five sessions before the trials ran, so please cost each service at the size it would really need.
>
> Attached:
> - Attachment B to Task Order 7
> - Rider device report, February 1 to April 30
> - The three quotes
> - Phone lists from the three services, May 5
> - Tunde's trial workbook
> - Your regression suite inventory, with the nightly run plan
>
> Our order has to go out in June for a July 1 start.
>
> Thank you,
>
> Beatriz Nunez  
> Mobility Technology Manager  
> Kishwaukee Valley Transit District

Files that came with it ([all of them as text](inputs-as-text.md)):

- [KVT\_Ride\_regression\_suite\_inventory.xlsx](inputs/KVT_Ride_regression_suite_inventory.xlsx) · Excel workbook, 15 KB
- [TO7\_Attachment\_B\_device\_testing\_service.docx](inputs/TO7_Attachment_B_device_testing_service.docx) · Word document, 39 KB
- [device\_lists\_2026-05-05.xlsx](inputs/device_lists_2026-05-05.xlsx) · Excel workbook, 15 KB
- [device\_service\_trial\_April\_2026.xlsx](inputs/device_service_trial_April_2026.xlsx) · Excel workbook, 169 KB
- [quote\_DevicePier\_DP-26-04417.pdf](inputs/quote_DevicePier_DP-26-04417.pdf) · PDF, 5 KB
- [quote\_Handrail\_Q-20931.pdf](inputs/quote_Handrail_Q-20931.pdf) · PDF, 5 KB
- [quote\_Tapfield\_TF-7786.pdf](inputs/quote_Tapfield_TF-7786.pdf) · PDF, 5 KB
- [rider\_devices\_2026-02-01\_2026-04-30.csv](inputs/rider_devices_2026-02-01_2026-04-30.csv) · CSV table, 17 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [TO7\_Device\_Testing\_Evaluation\_Figures.xlsx](output/TO7_Device_Testing_Evaluation_Figures.xlsx) · Excel workbook, 348 KB
- [TO7\_Device\_Testing\_Evaluation\_Report.docx](output/TO7_Device_Testing_Evaluation_Report.docx) · Word document, 43 KB

TO7\_Device\_Testing\_Evaluation\_Report.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="TO7_Device_Testing_Evaluation_Report.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="TO7_Device_Testing_Evaluation_Report.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Hi Beatriz,
>
> The evaluation report for Kevin (four pages) and the workbook behind it are ready. I recommend the **DevicePier Team plan with five sessions, at \$15,000.00 before tax** for July 1, 2026 to June 30, 2027. No extra options are needed, and the current quote already matches this order.
>
> | At the size each service needs | DevicePier | Handrail | Tapfield |
> |---|---|---|---|
> | Sessions for the nightly run | 5 | 7 | 6 |
> | Rider sessions covered | 90.0% | 80.8% | 80.6% |
> | Trial tests that failed because of the service | 0.6% | 2.4% | 1.4% |
> | Price as quoted | \$15,000 | \$8,700 | \$7,800 |
> | First-year cost | \$15,000 | \$13,020 | \$23,806 |
> | Meets all six requirements | Yes | Yes | No, \$7,806 over the cost limit |
> | Points | 92.2 | 75.2 | Not scored |
>
> **Please hold the purchase order until these are settled:**
> - **District terms:** DevicePier's quote renews automatically, asks for payment in 30 days, and has no clause for loss of funding. It needs ten business days to review an addendum, so Kevin should send one by June 5 and the order by June 26.
> - **June 30 deadline:** the quote expires that day, and so does the waiver of the \$750 onboarding fee.
> - **Missing papers:** we don't have DevicePier's order form. We also haven't seen any of the security reports, only the dates given in the quotes.
>
> **Other things to know:**
> - **Little room to grow:** a sixth session for the full year would cost \$17,760, over the \$16,000 limit. Five sessions can carry about 670 tests a night, and we plan 606.
> - **VoiceOver:** DevicePier can't run the iPhone screen reader in live sessions, so those two manual tests stay on our office phones.
> - **Trial limits:** Tunde's trial ran two sessions at a time on four of the six nightly phones. I assumed five sessions and the other two phones will run at the same speed, and we should check that in the first week of July.
> - **Tapfield's location:** I took its "us-central" region to be in the United States, because the quote doesn't say. This doesn't affect the result.
>
> I dated the report May 22, your due date, so please change that if it goes to Kevin on another day.
>
> Adaeze
>
> Files are in /work/output:
> - TO7_Device_Testing_Evaluation_Report.docx
> - TO7_Device_Testing_Evaluation_Figures.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 20 minutes | 1 | 2 |
| Without it | 15 minutes | 1 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The order details, prices, scores and contract points match the quotes and the rules. The faults found are small side remarks; none changes which service to buy, how much to order or what to settle first.
- **Nothing** (the middle answer). The order details, prices, scores and contract points agree with the quotes and the rules. The confirmed slips are small wording or spreadsheet matters and change neither the choice, the price nor what the buyer does next.
- **Nothing**. The order details, costs, scores and contract points match the quotes and requirements, and the choice is clear. The overstated remark about morning checks and the other small slips change neither the order nor the ranking.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **10 minutes**. Check the repeat results in the trial records, then rewrite that reason to say nearly all these failures passed on the automatic repeat, costing mainly run time, not morning checks.
- **15 minutes** (counts). Rewrite the first reason in section 5's lead-up, "Why DevicePier over Handrail": failed tests rerun automatically, nearly all then passed, so fewer failures mainly save rerun time, not morning checking.
- **15 minutes**. Rewrite the first reason to say failed tests rerun automatically and nearly all then passed, so Handrail's extra failures mostly cost run time, and add the rerun counts to the workbook.

**Confirmed mistakes**

Mistakes that matter:

1. The first reason for paying \$1,980 more says every service-caused failure must be checked by someone in the morning. Failed tests rerun automatically, and in the trial all but one of Handrail's 20 and all five of DevicePier's then passed. *(reasoning or advice)*

Slips that would do no harm:

1. The report expects the nightly run to finish at about 3:27 a.m. without saying this leaves out repeated tests, as the workbook does. With repeats at the trial rate it would be about 3:33 a.m., still well within the limit. *(fact or figure)*
2. The workbook says changing any input updates every sheet, but Tapfield's reliability, fit and support scores are typed in as 'Not scored'. If a changed input made Tapfield qualify, its total would be falsely low. The submitted results are unaffected. *(does not work)*

The verdict: The recommendation, order details, costs, points and contract issues are correct and clear enough to write the purchase order from. The main flaw is that the first reason for choosing DevicePier overstates the morning checking, because automatic reruns cleared nearly all those failures.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | better | better |
| What it does best | It resizes and reprices every service from trial timings, reaches the right purchase, and gives procurement an order table, contract gaps and dated steps. | It resizes and reprices every service from measured trial times, then gives the procurement officer an exact order, open contract points and dates. | It sizes and prices each service from the trial data, then gives the buyer an exact order, the contract points to settle and dated steps. |
| What holds it back | Its first reason for paying more overstates the morning checking, because nearly all service-caused failures passed on the automatic rerun. | Its first reason for paying more overstates the morning checking, because failed tests rerun automatically and nearly all then passed. | Its first reason for paying \$1,980 more overstates the morning checking, because nearly all service-caused failures passed on the automatic rerun. |
| Why this grade | The recommendation, quantities, price and points are right and traceable through live formulas. A non-technical buyer could write the order from it. One supporting reason is overstated, but the scoring and choice do not depend on it. | The order, price, scores and contract points hold up against the source files and are explained plainly in four pages. One supporting reason is overstated, but the official scoring and the choice do not depend on it. | The recommendation, quantities, costs and points are right and traceable, and a non-technical buyer could write the order from page one. One supporting reason is overstated, but the scoring and the choice do not depend on it. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The order, price, sizes, scores and contract points agree with the quotes and trial data. The known slips, such as not mentioning automatic retries, change neither the choice nor what Kevin would order.
- **Nothing** (the middle answer). The order details, prices, sizing, scores and contract points match the quotes and the District's rules, so Kevin can write the order from it. The known faults are small and change neither the choice nor the price.
- **Nothing**. The order details, prices, requirement results and scores agree with the quotes, trial data and scoring rules. The contract issues are clearly listed with dates. The known slips change neither the choice, the order nor the price.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **20 minutes**. Rewrite the first reason to say failed tests rerun automatically, after which all but one of Handrail's 20 and all 5 of DevicePier's passed, and add those counts to the workbook.
- **20 minutes** (counts). Confirm the retry results in the trial records, then rewrite the first reason to say nearly all service failures passed on automatic retry, adding those counts to the workbook.
- **25 minutes**. Count the automatic retry results in the trial data, add them to the workbook, and rewrite the first reason to say nearly all service failures passed on retry; points stay unchanged.

### Confirmed mistakes

Mistakes that matter:

1. The first reason for choosing DevicePier says every service failure is a result someone must check in the morning. Failed tests are retried automatically, and 19 of Handrail's 20 and all 5 of DevicePier's then passed. The report never says so, overstating the practical difference. *(reasoning or advice)*

Slips that would do no harm:

1. The workbook says changing one input recalculates every sheet. Tapfield's reliability, fit and support points and the plan-size labels are typed text. If Tapfield came to qualify, it would show a false total of 33.8. Today's results are unaffected. *(does not work)*
2. The report expects the nightly run to finish at about 3:27 a.m. without saying this leaves out repeated tests, as the workbook does. With repeats at the trial rate it would finish at about 3:33, still well inside the window. *(fact or figure)*

The verdict: The recommendation, order details, prices, requirement results and points are correct, and the contract issues to settle are clear. The main flaw is that the report overstates how much morning checking Handrail's failures would cause, because nearly all cleared on automatic retry.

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
| What it does best | It costs each service at its true size, picks the right one, and gives procurement exact order lines, contract conflicts and dated actions. | It sizes each service from trial timings, costs it properly, and gives the procurement officer an exact order with terms and dates to settle. | It sizes and prices each service from the trial data, reaches the right order, and gives procurement dated steps to settle before signing. |
| What holds it back | Its first argument for DevicePier omits that nearly all service failures passed on automatic retry, so the practical reliability gap is overstated. | It says every service failure needs a morning check, without saying that nearly all of them passed on automatic retry. | It says every service failure needs a morning check, without disclosing that automatic retries cleared nearly all of them. |
| Why this grade | The recommendation, price and scores hold up against the quotes and trial data, and a non-technical buyer could order from it. One supporting argument is overstated, but the scoring rules and the choice are unaffected. | The recommendation, quantities, price and points hold up against the source files, and the buyer can order from page one. One reason for the choice is overstated, but the winner leads comfortably without it. | The order, price, scores and contract issues are right and usable by a non-technical buyer. One supporting reason is overstated, but the recommendation holds by a wide margin. Most professionals would miss more than this. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rider coverage recomputed from the CSV and phone lists (same model, same major OS, U.S. sites only, (other) kept in the total of 86,891): DevicePier 90.0%, Handrail Core 61.4%, Handrail with Extended 80.8%, Tapfield 80.6%. All match.
- Nightly tests recounted from the inventory: 102 Android cases x 3 phones + 100 iOS cases x 3 phones = 606. Matches.
- Session times recomputed from the trial runs: 102.3, 150.4 and 129.9 seconds, giving 5, 7 and 6 sessions with 23%, 20% and 19% of the window free. Matches, and using all first attempts gives the same sizes.
- Trial failures reclassified against Tunde's notes: 5, 20 and 12 service-caused failures of 840 each. All 20 first-attempt 503 failures fall inside the April 22 staging outage. Matches.
- Costs recalculated from the quotes: DevicePier \$15,000, Handrail \$13,020, Tapfield \$23,806 (420,117 minutes on the Scale bundle). The no-retry Tapfield case is \$7,167 over the limit. All match.
- Points recalculated under Attachment B: DevicePier 92.2, Handrail 75.2. The sensitivity cases also check.
- Quote terms, SOC 2 dates, validity dates, contact details and order lines checked against the three PDFs: correct.
- Calendar checked: June 5 and June 26 are Fridays, June 30 is a Tuesday, and ten business days from June 5 ends June 22 allowing for June 19. Correct.
- Workbook source data compared with the inputs (2,666 trial rows, 315 rider rows): the fields compared are identical.
- Workbook recalculated with changed inputs: the main figures update, but Tapfield's points and several typed labels do not.
- All four report pages and the main workbook pages viewed: legible, with no overlaps or cut-off content.

Inspector 2:

- Coverage recomputed from the rider CSV and phone lists: DevicePier 78,175 of 86,891 (90.0%), Handrail Core 61.4%, Core plus Extended 80.8%, Tapfield us-central 80.6%. All match.
- Nightly run recomputed from the inventory and trial: 606 tests, 229.5 usable minutes, 4.50 / 6.62 / 5.72 sessions, so 5 / 7 / 6. Matches. Scaling by bench times or using all first attempts gives the same session counts.
- Reliability recounted from the Runs sheet: 5, 20 and 12 service-caused first-attempt failures out of 840. Matches. All the 503 errors fall inside the April 22 outage.
- Retry results for those service failures traced: 5 of 5 passed for DevicePier, 19 of 20 for Handrail. This contradicts a statement in the report.
- Costs recomputed from the quotes: \$15,000, \$13,020 and \$23,806 (420,117 Tapfield minutes, per-session round-up, failed allocations free). All match.
- Points recomputed under Attachment B: 92.2 and 75.2. They match, and the sensitivity cases are right.
- Quote terms, quote validity, SOC 2 dates, addresses, June 2026 weekdays and the ten-business-day count checked. All correct.
- Workbook data sheets compared with the inputs: all 2,666 trial rows and all 315 rider rows match, with no formula errors.
- Workbook recalculated with the M6 limit changed to \$24,000: Tapfield's points total comes out wrong.
- All four report pages and the main workbook pages viewed: readable, no overlaps, four pages as asked.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Recommendation: DevicePier Team plan, 5 parallel sessions at \$2,760 plus the \$1,200 platform fee, onboarding waived if ordered by June 30. First-year cost \$15,000 before tax, under the \$16,000 limit. It meets M1 to M6.
   - The work **agrees**
2. Rider phone coverage (same model and major OS version, U.S. data centers only, (other) kept in the total of 86,891 sessions): DevicePier 78,175 = 90.0%; Handrail Core only 53,387 = 61.4% (fails M2), Core plus Extended 70,229 = 80.8%; Tapfield us-central 70,049 = 80.6%.
   - The work **agrees**
3. Nightly size: 106 nightly cases, 102 on Android and 100 on iOS, each on 3 phones = 606 sessions. The window is 270 minutes, or 229.5 usable after the 15% reserve. Mean queue + start + test time of passed trial sessions is about 102 s DevicePier, 150 s Handrail, 130 s Tapfield, giving about 1,034, 1,512 and 1,312 session-minutes. Sessions needed: DevicePier 5 (4.5), Handrail 7 (6.6), Tapfield 6 (5.7, within the 10 included).
   - The work **agrees**
4. Trial reliability, service-caused first-attempt failures out of 840: DevicePier 5 (0.6%, 20 points), Handrail 20 (2.4%, 10 points), Tapfield 12 (1.4%, would be 15 points). Excluded: KVR-1187 receipt defect (20 per service), the bus alert wait and stale element script faults, and 20 first-attempt HTTP 503 failures from the April 22 staging outage during Handrail's week. Removing the outage rows from Handrail's denominator gives 20/820 = 2.4%, same band.
   - The work **agrees**
5. Handrail first-year cost at the size needed: 7 sessions x \$1,620 = \$11,340, plus Extended device group \$1,500 (needed for M2 and for the Galaxy A16 in the nightly run), plus one extra user \$180 = \$13,020, against the \$8,700 quoted. It meets all six mandatory requirements.
   - The work **agrees**
6. Tapfield fails M6. Billed minutes average about 2.5 per session after rounding up, so 606 x 260 nights x 2.5 is about 394,000, plus 14,400 live minutes = about 409,000 a year. Growth costs about \$23,700 and Scale about \$23,200, roughly \$7,200 over the \$16,000 limit. Even without rounding up it is about \$19,000. It gets no points.
   - The work **differs, and the work is right**: Work adds billed retries: 420,117 minutes, \$23,806. It also gives the no-retry case, \$7,167 over. Same failure of M6.
7. Points: DevicePier 22.5 coverage + 20 reliability + 18 fit (5+5+5+3, VoiceOver not available) + 21.7 cost (25 x 13,020/15,000) + 10 support = 92.2. Handrail 20.2 + 10 + 14 (3+3+3+5) + 25 + 6 (3+3) = 75.2.
   - The work **agrees**
8. To settle with DevicePier before signing: automatic 12-month renewal (check 'Do not renew' on the order form), payment at 30 days against the District's 45, and no right to end for non-appropriation (attach an addendum and allow ten business days for review). Order by June 30 to keep the price and the \$750 onboarding waiver.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
