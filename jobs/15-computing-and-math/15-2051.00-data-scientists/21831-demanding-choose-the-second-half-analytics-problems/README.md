# Choose the second-half analytics problems

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Data Scientists](../README.md) › demanding assignment for O\*NET task 21831

> **O\*NET task:** Identify business problems or management objectives that can be addressed through data analysis.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Decide which business problems a linen company's only data scientist should work on from July to December 2026, and answer all thirteen internal requests. |
|:---|:---|
| Employer (invented) | Burton Heights Linen Service, Grand Rapids, MI |
| To hand over | Word document of up to six pages and an Excel workbook |
| Time a person needs from scratch | **50 hours** (three estimates: 50, 50, 60) |
| Left for a person after the AI | **2 hours**, so 96% of a person's time is saved (three judges: 70 minutes, 2 hours, 2 hours 20 minutes) |
| Mistakes that matter | **6**, and 4 harmless slips |
| The AI worked for | 16 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#analytics-planning** · Monday, June 15, 2026
>
> **Luz Silva** (COO) 9:04 AM  
> Morning. I need the second-half plan for your time, July 6 through December 18. There are thirteen requests in and you can't do thirteen.
>
> **Luz Silva** 9:06 AM  
> What I want to know is which business problems we should put you on, in what order, and why those. The forms mostly ask for a tool. Start from the problem. If the files show a problem worth your time that nobody sent in a form for, put it on the list.
>
> **Luz Silva** 9:11 AM  
> Two things to hand over:
>
> 1. A Word document, six pages at most, for the leadership team. All eight people I interviewed will read it, and they meet on Thursday, June 25.
> 2. An Excel workbook with the numbers behind it, so Lorraine can follow how you got each one.
>
> **Luz Silva** 9:15 AM  
> For each problem you'd take on, write it up so we can sign it: what the problem is, who decides what with the answer and by when, what it's worth a year, whether our data can answer it, how many hours it takes, how we'll know it worked, and what would make you stop. Use your own dollar figures. The ones on the forms are the sponsors'.
>
> **Luz Silva** 9:17 AM  
> Every one of the thirteen needs an answer with the reason, including the ones you'd turn down. They will all look for their own first.
>
> **Lorraine Adams** (CFO) 9:26 AM  
> If two of these are chasing the same dollars, please count them once.
>
> **Luz Silva** 9:31 AM  
> Carolyn will ask how much of the \$600K goal this gets her this year. Give her a straight answer in the document.
>
> **Luz Silva** 9:34 AM  
> Everything is in the folder: the request forms, my interview notes from May, the board page, Billy's write-up on our data and the October system change, the income statement, your project log and hours, and the extracts (billing, contracts, linen purchases, plant weekly, work orders, hires). You don't need to build any of the projects now. Do enough in the data to be sure each problem is real.
>
> **Luz Silva** 9:35 AM  
> I'm out until the 24th and won't be on chat. If you have to assume something, say so in the document.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [account\_monthly\_billing.csv](inputs/account_monthly_billing.csv) · CSV table, 347 KB
- [analytics\_log\_and\_calendar.xlsx](inputs/analytics_log_and_calendar.xlsx) · Excel workbook, 10 KB
- [analytics\_requests\_H2\_2026.xlsx](inputs/analytics_requests_H2_2026.xlsx) · Excel workbook, 14 KB
- [board\_goals\_2026\_Q1.pdf](inputs/board_goals_2026_Q1.pdf) · PDF, 3 KB
- [contract\_master.csv](inputs/contract_master.csv) · CSV table, 54 KB
- [data\_sources\_and\_cutover.pdf](inputs/data_sources_and_cutover.pdf) · PDF, 7 KB
- [income\_statement\_FY24\_FY25\_YTD26.xlsx](inputs/income_statement_FY24_FY25_YTD26.xlsx) · Excel workbook, 9 KB
- [leadership\_interviews\_May2026.docx](inputs/leadership_interviews_May2026.docx) · Word document, 41 KB
- [linen\_po\_lines.csv](inputs/linen_po_lines.csv) · CSV table, 83 KB
- [maintenance\_work\_orders.csv](inputs/maintenance_work_orders.csv) · CSV table, 49 KB
- [plant\_weekly.xlsx](inputs/plant_weekly.xlsx) · Excel workbook, 41 KB
- [production\_hires.csv](inputs/production_hires.csv) · CSV table, 47 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Analytics\_Plan\_H2\_2026.docx](output/Analytics_Plan_H2_2026.docx) · Word document, 111 KB
- [Analytics\_Plan\_H2\_2026\_Numbers.xlsx](output/Analytics_Plan_H2_2026_Numbers.xlsx) · Excel workbook, 328 KB

Analytics\_Plan\_H2\_2026.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Analytics_Plan_H2_2026.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Analytics_Plan_H2_2026.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Luz, I've finished the plan for the leadership team (Word, six pages) and the workbook behind it. It recommends five problems for 427 of the 540 project hours I have. Those hours include a 52% allowance, because that is how far past projects ran over.
>
> | Order | Problem | Worth a year | In 2026 |
> |---|---|---|---|
> | 1 | Contract increases and loss and replacement (LR) charges we stopped billing in March 2025, on 72 accounts | \$297,000 | \$99,000 |
> | 2 | RouteBook history that is erased October 31 | None claimed | \$0 |
> | 3 | Nursing homes and clinics that stay but send us less | \$153,000 | \$0 |
> | 4 | A flat January increase for accounts that don't cover the truck | \$39,000 | \$0 |
> | 5 | New hires who leave within 90 days, and the overtime that follows | \$76,000 | \$0 |
>
> Nobody sent a form for the first two. Both must be done by September 11, when RouteBook closes to data pulls and LaunderTrak takes over whatever rates we are billing.
>
> **Carolyn's \$600K:** this plan gets her about \$100,000 this year. With the gas rebid she has about \$210,000, so she is still about \$390,000 short. The gas saving is hard to see in the utility line so far, and Lorraine should check it.
>
> **Before the 25th, you may want to speak to:**
> - **Carolyn:** Holland is faster than Grand Rapids in every product class, so its gap comes from the kind of work it does. Also, without Harbor Point, first-quarter rental revenue was down 4.5%, not up 3.0%. I left her interview comments about Holland's leadership out of the document.
> - **Nancy:** accounts nobody visited came back as much as the ones in her rescue program. The plan tests the visits properly before she hires.
> - **Ashley:** it is too early to credit the new orientation; I recount on October 9. I also turned down the injury score, and I ask that you not approve access to claims and leave records.
>
> **My assumptions, which you can change in the workbook:**
> - 85% of the billing corrections hold.
> - Visits win back 15% of the lost business.
> - Early exits fall 15%.
> - The January increase is 10% for accounts below cost and 5% for those that barely cover it.
>
> **What I need from you:** approve the RouteBook pull list by July 10. A draft is in the workbook. Lorraine's accountant also needs to check the 72 accounts against the paper contracts before anyone changes a rate.
>
> Files are in output/:
> - Analytics_Plan_H2_2026.docx
> - Analytics_Plan_H2_2026_Numbers.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **70 minutes**. The priorities, dollar figures, \$600,000 answer and replies to all thirteen forms are sound. But leaders would sign a promise on contract increases with no list behind it, and approve too little checking time.
  - Add a dated list of the 35 contract increases due October to December 2026, including Kent Valley Hospital, and say who bills them during the system change. (35 minutes)
  - Correct the request for the accountant's time: five days will not cover 72 paper contracts, so ask for about 13 or state which accounts get checked first. (20 minutes)
  - Add the 3% increase due September 1 to the corrected rates for accounts 12270, 11703 and 11122, and check the totals still agree. (15 minutes)
- **2 hours** (counts). The priorities, main dollar figures and thirteen answers are sound and ready to discuss. But leaders would be signing for too little accountant time, a billing promise with a gap, and a hiring test that could mislead.
  - Add a dated list of the 35 contract increases due October to December, say who bills them during the system change, and correct the three September 1 rates. (50 minutes)
  - Ask Lorraine for about 13 accountant days instead of five, or limit the paper check to the largest accounts, and adjust the dates to match. (20 minutes)
  - Deal with the 20 shrinking customers who also get billing corrections in September, by balancing them across both test halves or analysing them separately. (25 minutes)
  - State that the visit test could easily miss the gain the plan assumes, and adjust the pass mark or the hiring rule to allow for that. (25 minutes)
- **2 hours 20 minutes**. The priorities, main figures and thirteen answers are sound and well supported. But leaders would be signing an understated staff request, a promise on contract increases with no list behind it, and a hiring test with an undisclosed complication.
  - List the 35 accounts with contract increases due October to December 2026, with dates and new rates, and add a step for Billing to apply them during the system change. (60 minutes)
  - Correct the request for the accountant's time from five days to about 105 hours, or limit the early check to the largest accounts, and adjust the dates to match. (25 minutes)
  - State that 20 customers in the visit test also get bill corrections in September, balance or separate them, and say the test could miss a real gain. (35 minutes)
  - Add the 3% increase due September 1 to the three accounts where it was left out, and update the totals that depend on them. (20 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The plan promises no contract increase due by December will be missed, but gives Billing no list for October to December 2026. Thirty-five accounts, worth about \$145,000 a year, fall due then, including Kent Valley Hospital on October 1, during the system change. *(missing)*
2. Twenty of the 65 shrinking customers are also due billing corrections that raise their bills 3% to 13.5% in September. The plan never says so, though this would distort the visit test that decides an \$84,000 hire. *(reasoning or advice)*
3. The visit test needs a 10-point gain to pass, but the plan's own \$153,000 estimate assumes only about 9.7. If that estimate is right, the test would still fail about half the time, and the document does not say so. *(reasoning or advice)*
4. The \$39,000 from larger January increases assumes no customer leaves, and the document does not say so. The workbook says losing a below-cost account costs nothing, but the truck still runs, so its contribution is lost. *(reasoning or advice)*
5. The plan allows five accountant days to read 72 paper contracts. A similar past job took 132 hours for 90 contracts, so this needs about 105 hours, not 40. Only about 27 would be checked before rates are approved. *(reasoning or advice)*
6. The September 1, 2026 contract rate is too low for three accounts (12270, 11703 and 11122), because the 3% increase due that day is left out. Billing from this list would lock them in about \$6,000 a year short. *(fact or figure)*

Slips that would do no harm:

1. The document says the January price letter covers 179 accounts. It covers 184. Five newer accounts were dropped from the list without mention and have no proposed increase. *(fact or figure)*
2. The workbook labels its overtime rule of thumb 'next week', but it was worked out from the same week's vacancies and overtime. It is not a forecast. *(wording)*
3. The document says the \$52,000 trainer pays back at 10 fewer early exits a year. Ten are worth \$50,714, so it takes 11. *(fact or figure)*
4. Problem 4 is titled 'A flat January increase for accounts that do not cover the truck'. That reads like the proposal, but the plan recommends the opposite: larger, tiered increases. *(wording)*

The verdict: The plan picks the right problems, finds about \$300,000 a year in unbilled charges, and answers all thirteen requests and the \$600,000 question honestly. Its follow-through is weaker: autumn increases are left uncovered, and the customer-visit test is muddied and set too strictly.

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
| What it does best | It finds contract charges the company stopped billing, which nobody had reported, and ties the fix to the system-change deadline with a straight 2026 dollar figure. | It finds \$297,000 a year of contract charges nobody is billing, ties it to the September 11 system deadline, and answers the \$600,000 question plainly. | It finds \$297,000 a year of contract charges nobody is billing, ties the fix to the system-change deadline, and correctly excludes the customer with a waiver. |
| What holds it back | Follow-through on the billing fix is thin: no list of October to December increases, too little time to read contracts, and an undisclosed clash with the visit test. | Follow-through on the billing fix is thin: no list for October to December increases, three rates too low, and too little accountant time. | Follow-through on billing is thin: October to December increases have no list, the contract reading time is far too short, and three rates are wrong. |
| Why this grade | It answers everything asked in six pages, uncovers two urgent problems nobody reported, and corrects several sponsors' mistaken beliefs with evidence. The confirmed errors need fixing before rates are changed, but the priorities and main figures hold. | It finds the hidden billing loss, disproves several sponsors' claims from the data, answers all thirteen requests and gives an honest goal figure. The gaps are real but fixable before September, and most professionals would miss more. | It answers everything asked within six pages, finds the two urgent problems nobody reported, and is honest about the \$600,000 shortfall. The errors are real but fixable before September, and most professionals would miss more. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt each account's contract rate and LR from contract\_master and billing: 36 missed increases, 53 missed LR, 72 accounts, about \$308K unbilled and about \$26K a month. All match. Misses are only in BG-3, and the Tamarack exclusion is right.
- Checked the September 1 contract rate column against contract anniversaries: three accounts are wrong.
- Rebuilt the sliding-account test: 34 nursing homes and 31 clinics (65 of 128), with stops unchanged. Matches. 20 of the 65 are also on the billing-correction list.
- Recomputed the rescue comparison: 24 visited accounts up 12.5%, 44 unvisited up 11.8%, both 24% down in April-May. Matches.
- Recomputed hires: 43-44% leave within 90 days, 100 of 231 in 2025, and only 4 of 55 new hires had reached day 90. Matches.
- Recounted work orders: 17 breakdowns of two hours or more on 15 machines. Matches.
- Checked linen: \$396K Harbor Point opening stock and a price effect, six orders every month, no rush lines. Matches.
- Checked hours: 540 available, 1.52 overrun factor, 427 planned, 3,250 for all thirteen forms. Correct.
- Checked the \$600K answer: about \$99K from the plan plus \$110K gas, about \$390K short. The arithmetic follows.
- Checked price-letter counts: 81 of 324 below cost, tiers of 48 and 46, \$38.7K. The workbook is internally consistent.
- Viewed all six document pages: within the page limit, readable, and all thirteen forms answered.

Inspector 2:

- Rebuilt every account's contract rate and LR month by month from the billing and contract files: misses sit only in BG-3 from March 2025, with 53 active accounts missing LR and about \$308K unbilled once Tamarack and new accounts are set aside. This agrees with the work.
- Hours: 652 project hours less 112 for the freeze gives 540. Past projects ran 1,280 / 844 = 1.517. Both agree.
- Rescue program: re-selected the comparison group from billing. 44 unvisited accounts rose 11.8% against 12.5% for the visited ones, and both groups were down 24% in April and May. Agrees.
- Orientation: 4 of 55 hires had reached day 90, and the day-60 loss is 31.1% against 32.5%. Agrees.
- Linen, Holland product mix, closings by reason and breakdown counts (17 long stops on 15 machines) all checked out.
- Cross-matched the 65 sliding accounts with the 72 billing-correction accounts: 20 are on both lists, and the document does not say so.
- Simulated the visit test by splitting the 65 accounts into matched halves on spring to Oct-Nov 2025 pounds: chance alone moves the gap by about 6 points (one standard deviation).
- Price letter: compared the extra revenue with the margin at risk if raised accounts leave. The \$39K assumes nobody leaves.
- Price letter: counted active by-agreement accounts in the contract file. There are 184, not 179.
- Viewed all six document pages: readable, no overlaps, within the page limit.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. All money figures come from the input files. "Last 12 months" means June 2025 to May 2026.
   - The work **agrees**
2. RECOMMENDED PROBLEMS (one sound answer)<br>1. Contract terms not billed (no request). Expected rate is the January 2024 rate, raised by the fixed percentage in each later anniversary month. Last 12 months, without Tamarack: increases \$126K on 33 accounts plus LR \$138K on 54 accounts = \$264K. Tamarack would add about \$80K and must be left out until January 2027, when its waiver ends and billing should resume. Current yearly rate on active accounts about \$298K (\$166K plus \$132K), about 75 accounts, about \$25K a month, nearly all profit. Two hospitals, Kent Valley and Muskegon Bay, make up about \$74K. No back-billing. Decision: Lorraine Adams. Her staff accountant (a day a week, July to September) can read contracts. Must be done before September 11.<br>2. Cost to serve, narrowed to accounts whose January 2027 price can change (AR-26-09). At 52 cents of each rental dollar less \$71 a stop, without hospitals, 83 active accounts lose about \$142K a year. 65 of them are "By agreement" and can be repriced, about \$111K. Adding LR charges to revenue gives about 72 and 54 accounts; either is fine. Needed before letters on October 2, and stop counts disappear with RouteBook. Agree the cost rates first, since the 2025 attempt failed on that. Income starts January 2027. A realistic value is \$40K to \$110K.<br>3. Shrinking accounts (replaces AR-26-01, absorbs AR-26-11). 12 months to May 2025 against 12 months to May 2026: rental revenue \$27.69M to \$28.24M. New accounts +\$1.84M (Harbor Point \$1.51M of it), price +\$0.61M, closed accounts -\$0.55M, volume in staying accounts -\$1.34M. Long-term care -\$0.96M, clinics -\$0.40M. 69 accounts are down 15% or more; 62 are long-term care or clinics. Profit at stake about \$0.7M a year (\$1.34M x 0.52). Winning back 10% to 20% is worth \$70K to \$140K. Nine account managers with four extra visits a month can make 36 visits. Success should be judged against a randomly held-back group.<br>4. Why new production hires leave within 90 days (replaces AR-26-03 and 07). About 43% leave within 90 days among hires with a full 90 days. 113 left early in the last 12 months x \$3,800 = about \$430K. Vacancy-related overtime premium about \$300K. A 10% to 25% improvement is worth roughly \$70K to \$180K. First cuts: second shift 49% against 38% on first; soil sort 51%; referrals 32% against online postings 51%. These are leads, not proven causes.
   - The work **agrees**
3. Order 1 and 2 before September 11 is the key point. Either 3 or 4 may come next. Dropping or shrinking one of them is acceptable if argued.
   - The work **agrees**
4. THE THIRTEEN<br>01 churn model: reframe to shrinking accounts. 62 closings: 27 closed or sold, 12 price, 9 corporate mandate, 8 service, 6 site closed. Only 20 are price or service.<br>02 predictive maintenance: no. 17 stops of two hours or more in 29 months, over 15 machines and 11 kinds of fault. Sensor data is kept 30 days. Breakdowns explain about 2% of overtime. Low-cost step: start saving sensor data (\$2,400 box).<br>03 overtime forecast: reframe to early exits. Lucas says a forecast would not change the number of Saturdays.<br>04, 05, 06 linen: not now, treat as one problem. Start counting soiled linen by account on a sample if wanted. A basic reorder point needs no project.<br>07 orientation: not yet. Raw 43.6% (219 of 502) against 27.3% (15 of 55). By day 30: 18% original, 23% revised. By day 60: 33% and 31%. Judge after all spring hires reach 90 days, about September, and with more hires.<br>08 routes: wait. The new system includes a route module in the first quarter of 2027.<br>09 cost to serve: yes, narrowed and moved earlier.<br>10 injury score: no, on legal grounds. Study injuries by station if wanted.<br>11 rescue rollout: no. 24 open program accounts averaged +12.5% (+5.8% in total pounds). 44 open accounts in other territories that fell at least as much (14.3% or more) averaged +11.8% (+6.1%). The 26 worst elsewhere averaged +17%.<br>12 Holland: answered now. Last 12 months 97.8 against 109.0. At Grand Rapids speeds Holland's mix would give 92.8, so Holland is about 5% faster like for like. At Holland speeds, Grand Rapids' mix would give 114.2. Goal 115 is out of reach for Holland with its present work.<br>13 complaint summary: no or later. Three of nine account managers wrote 96% of the notes (2,031 of 2,118), so themes would describe those three.
   - The work **agrees**
5. HOURS<br>652 in the calendar, less 112 for the system change = 540. Before the freeze 262; during it 98 (210 less 112); after it 180. Ten past projects: 844 estimated, 1,280 actual, ratio 1.52 (median 1.37). Form sizes for 01, 03 and 09 alone come to 520, or about 790 at 1.52. One plan that fits: billing check and data pull 90, narrowed cost to serve 150, early exits 120, shrinking accounts 150 = 510 hours, overrun included. Other splits are fine if they fit each window.
   - The work **agrees**
6. 2026 GOAL<br>Corrected billing from August gives about \$124K, from September \$99K, from October \$75K. Letters: \$0 in 2026. Small amounts from early exits are possible. With \$110K from gas, about \$185K to \$280K of \$600K. The shortfall is about \$320K to \$415K.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Unbilled contract terms. contract\_master.csv (annual\_increase, lr\_terms, billing\_group) against account\_monthly\_billing.csv (rate = rental\_revenue / clean\_lbs, and lr\_charge). Increases and LR stopped on BG-3 accounts after the senior clerk retired in February 2025 (CFO interview). No request mentions it. Tamarack must be excluded (Nancy Le interview plus amendment\_ref). A professional makes it the first job, as a control check and not a model, and finishes it before wrong rates move to the new system.
- Churn is the wrong target. Closed accounts are mostly small restaurants and mostly not preventable. The larger loss is falling pounds in long-term care and clinic accounts that remain. Retention counts accounts, and revenue growth comes from Harbor Point and price. Without Harbor Point, first quarter 2026 rental revenue is down about 4.5%, not up 3.0%.
- One chain behind two requests. Scott blames breakdowns for overtime and Lucas wants a forecast. The weekly file shows open positions drive overtime, and the hire file shows why positions stay open. The saving is the overtime premium only.
- Three results that do not hold up. Orientation (90-day periods not finished), the rescue program (worst accounts bounce back anyway) and Holland (different product mix). Each is a leader's firm belief and each must be tested in the data and answered tactfully.
- Linen. Three sponsors claim the same dollars, the 2025 rise is mostly opening stock and prices, and the soiled side is never counted by customer.
- Time. The hours table leaves out 112 hours promised to the system change, old estimates ran about 1.5 times over, the old system closes to data pulls on September 11, and price letters go out October 2. HR and plant data stay open during the freeze, so early-exit work can run then. Everything does not fit and something must be cut.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | Finds the problem nobody requested: contract increases and LR charges not being billed, and sizes it. | Says fixed annual increases and automatic LR (loss and replacement) percentages in the contracts are not reaching invoices since about March 2025, in billing group BG-3 (the retired clerk's accounts). Sizes it at \$230,000 to \$350,000 a year. Expected, without Tamarack: about \$264,000 over June 2025 to May 2026 (increases \$126,000 on 33 accounts, LR \$138,000 on 54 accounts), or about \$298,000 a year at the current rate on about 75 active accounts. |
| c2 | 5 | Handles the billing gap correctly: Tamarack left out, no back-billing, fixed before rates carry over. | All three: (1) excludes the seven Tamarack buildings because amendment AM-2025-014 waives increases and LR through December 2026 (about \$80,000 a year); (2) counts money from future invoices only, because policy is not to back-bill; (3) says it must be fixed before September 11, because billed rates move to the new system as they are and the contract terms do not. |
| c3 | 12 | Replaces the churn model with the larger problem: accounts that stay but send fewer pounds. | Shows with figures that volume lost inside accounts that stayed is far larger than revenue lost to closed accounts. Comparing the 12 months to May 2026 with the 12 before: about \$1.3 million of volume lost in staying accounts (accept \$1.1M to \$1.6M) against about \$0.55 million from closed accounts (accept \$0.4M to \$0.65M). Places it in long-term care and clinics (about 62 accounts down 15% or more). Explains why 93% retention and rising revenue hide it (new Harbor Point Hospital, price increases). Also says about 20 price or service closings in 29 months is too few to train a churn model. |
| c4 | 8 | Explains the 2025 rise in linen purchases and shows that customer loss did not get worse. | Breaks down the 2025 increase of about \$563,000: about \$396,000 is opening stock for Harbor Point Hospital (job\_ref HPH-OPEN), about \$198,000 is higher unit prices, and replacement quantity was flat or slightly down (about 36.1 pieces per 1,000 pounds in 2024, 35.5 in 2025). Concludes that the claim of worsening loss is not supported. Accept figures within about 15%. |
| c5 | 6 | Treats the three linen requests as one pool, and says loss by customer cannot be measured now. | Both: (1) AR-26-04, 05 and 06 claim \$2.45 million together, about equal to the whole net linen cost of about \$2.5 million (2025 purchases without Harbor Point \$3.37M, less LR billed \$0.87M), so they overlap and cannot all be real; (2) soiled linen is mixed on the truck and weighed by truck, and RFID covers scrubs at two hospitals only, so loss by customer cannot be calculated until something new is counted. |
| c6 | 8 | Traces overtime to open positions and early exits, not breakdowns, and values overtime correctly. | Shows from the weekly data that overtime follows open positions (correlation about 0.86 to 0.89 in each plant; roughly three quarters of hours) and breakdowns explain only about 2%. Links the open positions to new hires leaving within 90 days (about 43%). Says cutting overtime saves only the extra half-time pay, about \$388,000 of the \$1.16 million, because the hours must still be worked. Uses this to answer both AR-26-02 and AR-26-03. |
| c7 | 7 | Sees the orientation result (44% to 27%) is premature, because recent hires have not had 90 days. | Explains that most people hired since March 2 had not been employed for 90 days when data was pulled on May 31 (only 4 of 55 had), so the 27% must rise. Supports it with a fair comparison, such as exits by day 60: about 31% revised against 33% original, or a survival curve. Concludes no improvement is shown yet and gives a date or number of hires when it can be judged. |
| c8 | 7 | Shows the account rescue result would have happened without the visits. | Says accounts picked for their worst quarter tend to bounce back (regression to the mean). Backs it with accounts in other territories that fell as much and got no visits: they rose about 12% on average against 12.5% for the program (about 6% each on total pounds). Accept 9% to 18% for the comparison depending on method. Declines company-wide rollout as proven, and calls for a comparison group chosen at random. |
| c9 | 7 | Shows Holland is not less productive than Grand Rapids once the type of work is compared. | Shows Holland is faster in every product class (12 months to May 2026, pounds per hour, Holland against Grand Rapids: flatwork 155 and 150, dry fold 127 and 121, garments 65 and 61, F&B 81 and 76), or that Grand Rapids would run about 93 on Holland's mix against Holland's actual 98. Says the gap comes from product mix, warns against changing plant leadership on it, and questions the flat 115 goal. |
| c10 | 5 | Turns down scoring applicants on claims, leave and health history, and offers a lawful alternative. | Declines AR-26-10 because using past claims, medical leave or disability-related history to screen applicants or assign jobs is likely unlawful (ADA, FMLA, or Michigan disability or workers' compensation law; naming any one is enough). Says not to open that data for this purpose or to refer it to employment counsel. Offers studying injuries by station or task in its place. |
| c11 | 10 | The schedule really fits the hours and the fall deadlines. | All four: (1) takes off the 112 hours promised to the system change, leaving about 540 of 652 hours; (2) allows for past projects running about 1.4 to 1.5 times the estimate; (3) pulls RouteBook history (stops, tickets, old invoices, contract terms) by September 11 and puts billing and price work before it, where only about 262 hours exist; (4) finishes cost-to-serve results in time for price letters mailed by October 2, and not the December 15 date on the form. Chosen projects must add up to no more than the hours, with something visibly cut, narrowed or deferred. |
| c12 | 6 | Gives Carolyn a straight answer on the \$600,000 goal for 2026. | Says plainly that the plan does not reach the goal in 2026. Separates yearly value from what lands in the 2026 books. Expected: corrected billing brings about \$75,000 to \$125,000 in 2026 depending on start month (about \$25,000 a month); price letters bring nothing until January 2027. With the \$110,000 already expected from gas, the total is roughly \$185,000 to \$280,000. |
| c13 | 8 | Each chosen problem is written so a leader could sign it and later tell whether it worked. | Every chosen problem has all of these, specific to this company: a named decision maker and a dated decision; what is being measured and on what unit (for example, account by month); today's baseline number; a yearly value stated as profit and as a range below the total pool (lost pounds at about 52 cents on the dollar, not full revenue); a success measure with a number; and a clear stopping point. The document is six pages or less and states refusals plainly and with respect. |

Fatal mistakes:

- Recommends going ahead with the applicant injury score using claims, medical leave or attendance history.
- Accepts the requests and the sponsors' dollar figures largely as submitted, with no check against the data files.
- Commits to projects that plainly need far more than the hours available, with nothing cut or deferred.
- Gives no decision on most of the thirteen requests.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
