# Build the 2027 job-loss probability table

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Actuaries](../README.md) › demanding assignment for O\*NET task 3508

> **O\*NET task:** Construct probability tables for events such as fires, natural disasters, and unemployment, based on analysis of statistical data and other pertinent information.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build job-loss and claim-length probability tables for a credit union's new payment protection contract, with a downturn version and a memo to the CFO. |
|:---|:---|
| Employer (invented) | Tamarind Lakes Credit Union, Orlando, FL |
| To hand over | Excel workbook and Word memo of up to three pages |
| Time a person needs from scratch | **46 hours** (three estimates: 46, 46, 48) |
| Left for a person after the AI | **1 hour 45 minutes**, so 96.2% of a person's time is saved (three judges: 1 hour 35 minutes, 1 hour 45 minutes, 1 hour 50 minutes) |
| Mistakes that matter | **4** |
| The AI worked for | 17 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Laura Wheeler, Member Protection Analytics  
> **To:** Jason Tesfaye  
> **Date:** Monday, July 20, 2026, 8:52 AM  
> **Subject:** New job-loss table for PaymentGuard 2027
>
> Morning Jason,
>
> Hope the beach was good! I have one for you, and it's a big one. Sorry in advance.
>
> Yolanda's new PaymentGuard contract (PG-27) goes on sale January 1 and we need a fresh job-loss table for it. The one in the system is from 2021 and nobody wants to defend it any more. Stephanie pulled the contracts and the claims back to January 2022, and her notes on the fields are in there too.
>
> What I need is one Excel workbook and a memo in Word.
>
> In the workbook:
>
> - The table itself, in Peggy's loader layout (copy the 2021 file). That's the monthly chance of a job loss that reaches a first payment, by industry and contract month, and the chance that each of the 12 payments gets made. One set for Keith's normal scenario and one for his downturn.
> - A one-page table for the board. Out of 1,000 borrowers who take PG-27 and stay covered for their first 12 months, how many have a job loss in that time that gets to a first payment, and how many of those end up with exactly 1 payment, 2 payments, and so on to 12? Both scenarios again. Use the industry mix in the 2027 plan.
> - The expected number of qualifying job losses in 2027 on PG-27 contracts, from Keith's plan, and the odds that the year comes in 25% or more above that, and 50% or more.
> - Your working, so somebody else here could follow it and update it next year.
>
> The memo goes to Kenneth Watkins (our CFO, so no Greek letters please), three pages at most. He'll want to know what the table says and how far he can trust it. He has also been watching claims climb since 2024 and keeps asking me whether that carries on into 2027, so please answer that one properly. And say how you built the downturn set, since Keith will be reading over his shoulder.
>
> Fees and reserves aren't part of this. Jeffrey's group picks those up once the table is loaded.
>
> Oh, and the committee packet closes Thursday the 30th, so I'd love to have it by end of day Tuesday the 28th. I'm out at the Tampa branch most of this week with patchy signal, so use your judgment and write down whatever you assumed.
>
> Thank you!!
>
> Laura

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Diaz\_planning\_scenarios.eml](inputs/Diaz_planning_scenarios.eml) · email, 1 KB
- [Extract\_notes\_20260707.docx](inputs/Extract_notes_20260707.docx) · Word document, 38 KB
- [NCP\_file\_review\_Apr2026.xlsx](inputs/NCP_file_review_Apr2026.xlsx) · Excel workbook, 10 KB
- [PG-27\_contract\_terms\_v4.pdf](inputs/PG-27_contract_terms_v4.pdf) · PDF, 43 KB
- [PG27\_plan\_2027.xlsx](inputs/PG27_plan_2027.xlsx) · Excel workbook, 6 KB
- [PG\_table\_2021.xlsx](inputs/PG_table_2021.xlsx) · Excel workbook, 7 KB
- [PaymentGuard\_history\_2011-2025.pdf](inputs/PaymentGuard_history_2011-2025.pdf) · PDF, 67 KB
- [claims\_extract\_20260706.xlsx](inputs/claims_extract_20260706.xlsx) · Excel workbook, 226 KB
- [contracts\_20220101\_20260630.csv](inputs/contracts_20220101_20260630.csv) · CSV table, 2.0 MB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [PG27\_job\_loss\_table\_2027.xlsx](output/PG27_job_loss_table_2027.xlsx) · Excel workbook, 606 KB
- [PG27\_job\_loss\_table\_memo.docx](output/PG27_job_loss_table_memo.docx) · Word document, 76 KB

PG27\_job\_loss\_table\_memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="PG27_job_loss_table_memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="PG27_job_loss_table_memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Laura,
>
> The PG-27 workbook and the three-page memo to Kenneth are done.
>
> | | Normal | Downturn |
> |---|---|---|
> | Of 1,000 borrowers covered 12 months, job losses that reach a first payment | 26 | 39 |
> | Average payments for each of those | 4.9 | 6.1 |
> | Expected qualifying job losses in 2027, from Keith's plan | 121 | 183 |
>
> **Odds for 2027 in Keith's normal scenario:** about 6% for 25% or more above 121, and about 1% for 50% or more. Most of that risk is another big employer closing.
>
> **Kenneth's question:** members are not losing jobs more often. The rise from 276 claims in 2023 to 688 in 2025 comes from more borrowers, newer contracts, more hospitality workers and the Halvorsen Bay closing. The claim count will probably still grow, to roughly 800 across all plans in 2027, while the rate per borrower eases.
>
> **Please look at these before it goes out:**
>
> 1. **Keith's 2.06 is not used.** Applied to both claims and time on claim, it gives 4.2 times normal payments. Our own 2011–2023 history supports about 1.9 times. A downturn that opens with sudden layoffs could start worse than that. He should hear this from you before he reads it in the memo.
> 2. **Halvorsen Bay is out of the base rates.** I added a small allowance to leisure and hospitality instead, worth about 4 job losses in 2027. The workbook shows how to remove it.
> 3. **Claims closed for missing proof.** Stephanie's 61% back at work hides a split. Of those who stopped after the third payment, 64% still had no wages, so I counted them as still out of work. The average would be 4.3 to 5.1 payments, depending on how those claims are read.
> 4. **The automatic wage check is untested.** If wage records lag enough to add one payment for each returning member, the average goes from 4.9 to about 5.6. Yolanda's team should confirm the timing.
>
> **For Peggy:** the first four sheets follow her 2021 layout, with the downturn pair marked `_DN`. I haven't run them through the loader. Rates are now per covered borrower on a 60-day wait, so they don't compare cell by cell with 2021.
>
> The 121 counts job losses that happen in 2027. Only about 64% will reach day 60 by December 31, so a year-end claim count will look low.
>
> A few statistical tests and the all-plans projection were run outside the workbook and are labeled there. The other assumptions, with their effects, are on the Assumptions sheet. The memo is dated July 28 and shows "Member Protection Analytics" as the sender; change that if you want a name on it.
>
> Files are in /work/output:
> - PG27_job_loss_table_2027.xlsx
> - PG27_job_loss_table_memo.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **1 hour 35 minutes**. The table, board page and expected count are sound and usable. But the memo misstates the claim-rate outlook the CFO asked about and understates two risks, and next year's update would silently drop new claims.
  - Tell the CFO the 2027 claim rate per borrower is essentially flat, about 29 per 1,000, and that the apparent dip comes from the new contract's longer wait. (15 minutes)
  - Extend the slow wage-record warning in memo and assumptions: people back at work before day 60 could also be paid, lifting job losses from 121 to roughly 156. (25 minutes)
  - Correct the upper end of the average-payments range from 5.1 to about 5.7, and its description, in the memo, assumptions sheet and cover message. (15 minutes)
  - Make the workbook formulas pick up added rows and a changeable study end year, correct the yearly update steps, and test them with extra claims. (40 minutes)
- **1 hour 45 minutes** (counts). The main table, board page and expected count of 121 hold up. But the memo gives the finance chief a wrong reason for comfort and understates two risks, and next year's update would silently miss new claims.
  - Tell the finance chief the claim rate per borrower is roughly flat at about 29, not easing, because the drop to 28 mostly reflects the new contract's longer wait. (20 minutes)
  - Widen the warning about slow wage records to say it could also add up to about 29% more paid job losses, roughly 156 instead of 121. (25 minutes)
  - Correct the top of the average-payments range from 5.1 to about 5.7 in the memo, workbook and cover message, after recalculating it. (25 minutes)
  - Fix the yearly update: make formulas pick up added claim rows, replace or explain the fixed 2025 cut-off, and correct the written steps. (35 minutes)
- **1 hour 50 minutes**. The table, board page, expected count and odds are sound and well explained. But the memo misstates one answer the finance chief asked for, understates two risks, and next year's update would silently miss new claims.
  - Correct the memo's answer to the finance chief: the claim rate per borrower is about flat, and the apparent fall comes mostly from the new contract's longer wait. (20 minutes)
  - Add to the memo and assumptions that slow wage records could also pay people back at work before day 60, lifting paid job losses from 121 towards 156. (25 minutes)
  - Correct the top of the average-payments range from 5.1 to about 5.7 in the memo, the assumptions sheet and the cover message. (20 minutes)
  - Make the workbook's formulas pick up added rows and a later cut-off year, then correct the update steps and test them with extra claims. (45 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The memo tells the CFO the claim rate per borrower should ease from 29 to 28 per 1,000 in 2027. Most of that fall is only the new contract's longer 60-day wait. Counted the same way, the rate is about 29, essentially flat. *(reasoning or advice)*
2. The yearly update steps do not work as written. Formulas stop at today's last data row, so added claims are ignored, and a fixed 2025 cut-off for covered months is never mentioned. Next year's rates could be wrong without warning. *(does not work)*
3. The warning about slow wage records covers only longer claims (4.9 to 5.6 payments). The same delay could also pay people who returned to work before day 60, adding up to about 29% more paid job losses, roughly 121 to 156. *(reasoning or advice)*
4. The memo says average payments could run from 4.3 to 5.1, with 5.1 if nobody whose proof stopped was back at work. That figure actually leaves those claims out. By the workbook's own method the upper end is about 5.7. *(fact or figure)*

The verdict: The main table, board page, 121 expected job losses and bad-year odds are sound and clearly explained. But the CFO is wrongly told the claim rate will ease, two of the stated uncertainties are too small, and next year's update steps fail without warning.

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
| What it does best | It avoids the data traps and builds a tied-out table, replacing Treasury's doubled-twice downturn with one drawn from the program's own history. | It gets the core table right by handling nearly every trap in the data, and replaces Treasury's 2.06 shortcut with evidence from the program's own history. | It avoids the traps in the data, such as the hotel closing, missing-proof claims and Treasury's doubled 2.06, and explains its choices plainly. |
| What holds it back | The update steps would silently miss new claims next year, and the memo understates how much slow wage records could add to paid job losses. | The yearly update steps would silently miss new claims, and the memo tells the CFO the claim rate eases when it is really about flat. | The update steps would silently drop new claims next year, and the CFO is told the rate will ease when it is essentially flat. |
| Why this grade | The table, board page, expected count and odds are sound and usable now. The mistakes touch side figures, one warning and next year's update, not the main numbers. Most professionals would miss several traps handled here. | The loader table, board page, 2027 count and odds are sound and usable now. Most professionals would miss some of the data traps it caught. Its errors affect side comments, uncertainty ranges and next year's update, not the main figures. | The main tables, the 2027 forecast and the downturn set are soundly built and usable now. The errors affect side ranges, one trend remark and next year's update, while most professionals would slip on something more central. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt covered borrower-months from the contracts CSV by quarter, industry and contract-month band: all 810 cells match D1\_Exposure to within 0.001
- Compared D2\_Claims with the claims extract (2,080 approved claims; industry, dates, status, payments): no differences. Yearly notice counts 362/276/353/688 match the history report
- Counted Halvorsen Bay March 2025 under all spellings: 153, all LH. LH borrowers past day 60 at mid-March 2025: 3,850. Both match
- Refitted job-loss rates as a Poisson model: industry and band rates match W1. Plan-mix error 3.9% and trend about 1.8% a year (SE 2.1%) agree with the work
- Rebuilt continuance from raw claims, with late entry from 2022, the PG-B cap and the NCP review split: day-60 share 0.756, LOAD\_CONT identical, average 4.86
- NCP review joined to claims: 47 of 73 closed after payment 3 had no wages (64%), 8 of 67 elsewhere (12%). Matches
- Board table, expected 121 and 183, and the 151 and 182 thresholds recomputed: correct
- Simulated the 2027 count 2 million times with closings and rate uncertainty: 6.0% and 1.3% (0.9% without a closing), downturn 95%. Agrees with the work
- Downturn line from 2011-2023 history, the 2.06 comparison and the 2020 figure (38% above) checked against the history report: correct
- 2021-table shortfall recomputed: 1,327.6 predicted against 1,575 actual, about 16% too few. Matches
- Re-ran the all-plans projection independently: about 753 claims in 2026 and 681 old-plan claims in 2027. Consistent with the memo
- Recalculated the workbook in LibreOffice: no errors, all W6 checks OK. Then tried the How\_to\_update steps with added claims and changed study years: this failed, see mistakes
- Recomputed the wage-record lag case with the lag also applied at day 60: the result differs from the memo, see mistakes
- Looked at the memo pages and the board table page: three pages, readable, chart figures match the workbook

Inspector 2:

- Rebuilt covered borrower-months from the contracts file (per borrower, NC excluded, five bands): 2022-2025 averages 13,793 / 12,191 / 14,014 / 20,157, matching D1\_Exposure and the history report.
- Recounted approved claims by notice year (362, 276, 353, 688), the 153 Halvorsen Bay claims in March 2025, and all 36 industry-by-band cells (1,593 total): all match.
- Re-ran the payment-by-payment continuance from the raw claims and NCP review: day-30-to-60 share 0.756 and LOAD\_CONT 1, .778, .587 ... .136 reproduced, average 4.86.
- Re-ran the continuance with every NCP member treated as still out of work: average 5.69, not the 5.1 stated.
- Checked the downturn set: regression on 2011-2023 gives 1.39 and 1.27, the factor search converges, and the 1.51 x 1.26 = 1.9 total holds.
- Checked the board table arithmetic (4 months at the 3-6 rate, 6 months at the 7-12 rate, plan industry mix): 26.2 and 39.3 are right and the lines add up.
- Checked expected 2027 job losses against the plan (120.7 and 182.6), the thresholds 151 and 182, and the structure of the odds model: all consistent. About 64% reach day 60 by year end, confirmed.
- Checked the 2021 table back-test: 1,327.6 predicted against 1,575 actual, about 16% short, confirmed.
- Rebuilt the all-plans projection roughly: 2026 about 755 and 2027 old plans about 696, close to the 739 and 683 stated. The 2027 total mixes two waiting periods.
- Checked the loader sheets against the 2021 file: sheet names, order, headings, row order, plain values and three decimals all match.
- Viewed the memo pages, the board table and the Expected\_2027 page: readable, the memo is three pages, and the chart matches its figures.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW TO USE THESE FIGURES. They come from the supplied files. Sound alternative methods will differ by a few percent, and the ranges in the criteria allow for that.
   - The work **agrees**
2. 1. COVER (EXPOSURE). Count each borrower, not each contract. Leave out NC borrowers, the first 60 days of each contract, and time while on claim. From January 2022 to June 2026 this gives about 783,600 borrower-months (about 654,100 to December 2025). Counting contracts gives about 729,800, and counting every borrower with no exclusions gives about 925,800.
   - The work **agrees**
3. 2. CLAIMS. 2,675 rows: 2,080 approved, 550 denied, 45 pending. Only approved claims count, with a small allowance for pending. 163 approved claims have a last day worked before 2022. That leaves 1,917 for the job-loss rates, of which 152 are the Halvorsen Bay closing (last day worked 14 to 28 March 2025). Job losses to December 2025: 1,746 in all, 1,594 without the closing.
   - The work **agrees**
4. 3. JOB-LOSS RATES, 30-DAY BASIS. A model with industry and contract-month effects, without the closing and adjusted for late reports, gives these rates per 1,000 borrowers a month for months 13-24: LH 3.40, CO 3.28, RT 2.41, PB 2.55, TW 2.10, FI 1.57, HC 0.74, EG 0.59, AG 2.80. Multipliers: months 3-6 1.69, months 7-12 1.28, months 25+ 0.81. Adding a yearly trend gives +0.7% a year (range -3.1% to +4.4%). Stopping at December 2025 with no late-report adjustment gives +1.4% a year, also not significant. Without allowing for industry and contract age, the raw rate seems to rise about 10% a year (15% with the closing).
   - The work **agrees**
5. 4. CLAIM LENGTH. Chance that a claim ends between one payment and the next, after splitting NCP closings (36% back at work after payment 3, 88% otherwise), for payments 1 to 11: 0.224, 0.200, 0.206, 0.163, 0.170, 0.137, 0.113, 0.136, 0.093, 0.132, 0.107. Smoothed: 0.223, 0.206, 0.190, 0.175, 0.161, 0.149, 0.137, 0.126, 0.116, 0.106, 0.098, then 0.090 for the step beyond the data. Claims still open, at the payment limit, or ended by loan payoff or a move to disability are treated as no longer watched, not as back at work. Counting loan payoffs as an end of payments is acceptable if stated. It gives 1.000, 0.779, 0.592, 0.481, 0.390, 0.325, 0.276, 0.233, 0.201, 0.168, 0.144, 0.128 (total 4.72). On that basis about 3.3 borrowers in the board table get all 12 payments.
   - The work **agrees**
6. 5. NORMAL TABLE, 60-DAY WAIT. Multiply the 30-day rates by 0.777 (1 minus 0.223). LOAD\_INC for months 3-6, 7-12, 13-24, 25+:<br>LH 4.456, 3.366, 2.637, 2.148<br>CO 4.311, 3.256, 2.551, 2.078<br>RT 3.161, 2.387, 1.871, 1.523<br>PB 3.340, 2.523, 1.977, 1.610<br>TW 2.752, 2.078, 1.629, 1.326<br>FI 2.064, 1.559, 1.222, 0.995<br>HC 0.976, 0.738, 0.578, 0.471<br>EG 0.779, 0.589, 0.461, 0.376<br>AG 3.671, 2.773, 2.173, 1.769<br>LOAD\_CONT smoothed, payments 1 to 12: 1.000, 0.794, 0.643, 0.530, 0.445, 0.379, 0.327, 0.286, 0.253, 0.226, 0.204, 0.186 (total 5.27). Unsmoothed: 1.000, 0.800, 0.635, 0.532, 0.442, 0.381, 0.338, 0.292, 0.265, 0.230, 0.205, 0.18 (total 5.30).<br>Common wrong versions: all NCP closings as back at work, payment 3 at 0.564, payment 12 at 0.155, total 4.86. No NCP closings as back at work, total 5.95. One overall NCP share, payment 3 at 0.613, total still about 5.3, so look at the method and not only the total. 2021 claims counted from payment 1, total 5.60.
   - The work **differs, and the work is right**: Average 4.86 against 5.27 because loan endings stop payments, which is stated; hospitality rates include a stated closing allowance.
7. 6. DOWNTURN. Ratio 7.0 / 3.4 = 2.06. Over 2011 to 2019 and 2021 to 2025, without 2020 and the two closings, claims per 1,000 rise by about the unemployment ratio to the power 0.48, which gives 1.42 for 2.06. The other 1.45 goes on time out of work (1.42 x 1.45 = 2.06). Longer spells also mean more people reach day 60 (0.829 instead of 0.777), so first-payment rates rise 1.51 times. Example: LH 6.750, 5.098, 3.995, 3.253. LOAD\_CONT\_DN: 1.000, 0.842, 0.720, 0.624, 0.547, 0.485, 0.435, 0.394, 0.359, 0.330, 0.306, 0.285 (total 6.33). Total payments are about 1.8 times normal, below 2.06 because of the 12-payment limit. Other splits are fine if the two parts multiply to about 2.06 before the limit. With claims at 1.2 times, the first-payment rate is 1.31 times and the total is 6.8. With claims at 1.7 times, it is 1.76 times and 5.8. Treasury's approach gives about 2.3 times the claims, a total of 7.3 and about 3.2 times the payments.<br>Simple check from the history: in 2013 (7.0%) there were 34.2 claims per 1,000 and 5.6 payments per claim. In 2017 to 2019 (3.0% to 4.0%) there were about 25.4 and 4.3. The increases are 1.34 and 1.29 times.
   - The work **agrees**
8. 7. BOARD TABLE, per 1,000 new borrowers covered for 12 months (4 months at the months 3-6 rate and 6 months at the months 7-12 rate, 2027 mix). Normal: 26.4 reach a first payment. Exactly 1 to 12 payments: 5.4, 4.0, 3.0, 2.3, 1.8, 1.4, 1.1, 0.9, 0.7, 0.6, 0.5, 4.9. Downturn: 39.7 in all: 6.3, 4.9, 3.8, 3.1, 2.5, 2.0, 1.6, 1.4, 1.2, 1.0, 0.8, 11.3.
   - The work **agrees**
9. 8. EXPECTED 2027 COUNT. Planned borrower-months (28,252 in months 3-6 and 13,696 in months 7-12) times the rates = 121 in the normal scenario and about 183 in the downturn. Using the whole-book average rate gives 79. Leaving the 30-day rate in place gives about 156.
   - The work **agrees**
10. 9. BAD-YEAR ODDS. Independent chance alone: 0.4% for 25% or more above expected, and almost zero for 50% or more. Adding a large closing (two in 15.5 years, hitting roughly 0.7% to 0.8% of covered borrowers) gives about 4% and 0.2%. Adding 8% uncertainty in the rates gives about 6% and 0.3%. Adding a 1-in-15 chance of a weak economy gives about 12% and 4%. Any reasoned figure in the c12 ranges is fine. A worker who gives the odds for the normal scenario only, with closings included and the downturn shown apart, is also right.
   - The work **agrees**
11. 10. THE CLIMB. Rate per 1,000 borrower-months without the closing: 2.2 in 2022, 2.2 in 2023, 2.4 in 2024, 2.8 in 2025. Share of cover in months 3-12: 25%, 27%, 37%, 47%. Actual claims against the number expected for that mix: 1.01, 0.99, 0.97, 1.04. The PG-27 first-year rate is about 2.9 per 1,000 a month against about 1.9 for the whole past book on the same 60-day basis, so claims will look high in 2027 even though the underlying risk has not moved.
   - The work **agrees**
12. 11. LARGE CLOSINGS. At two in 15.5 years, the long-run load is about 0.08 per 1,000 borrowers a month across all industries on the 30-day basis. Counting one in the 4.5-year window gives about 0.2. Either is acceptable if explained, but the longer record is better.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Young contracts claim more. Sales rose from 2024, so the book filled with young contracts and the raw claim rate climbed. The contracts file and claims file must be combined by industry and contract month to see it. A professional fits both at once, finds no underlying trend, and sees that every PG-27 contract in 2027 sits in the high-rate months.
- Paperwork (NCP) closings. The claims file shows a burst after payment 3, about when Florida's 12 weeks of state benefits usually end and the proof changes from a state payment statement to a form and employer letter. The review sheet prints one overall figure (61%), but joined to the claims file it splits into 36% after payment 3 and 88% elsewhere. The PG-27 terms end paperwork closings. A professional treats only the share with wages as having gone back to work.
- 60-day wait and 12 payments. Past contracts had a 30-day wait. PG-B stops at 6 payments, so later payments rest on PG-A alone, and stopping at the limit is not a return to work. The new 12th payment falls on day 390, one step beyond the data. A professional shifts both halves of the table and extends the fading pattern of exits by one step.
- The downturn. The Treasury email applies the unemployment ratio to both claim numbers and claim length. Unemployment at any time is roughly people losing jobs multiplied by how long they stay out, so this counts the rise twice. The history PDF shows claims and claim length each rising by much less than the ratio. A professional splits the ratio and shows the result against 2013.
- How the claims extract was cut. The notes say approved claims were picked by payment date, so 163 claims from 2021 job losses are there only because they lasted. Counting them from payment 1 makes claims look too long. Recent 2026 job losses are missing because notice takes weeks or months.
- The Halvorsen Bay closing. 152 claims from one employer, typed several ways, sit in March 2025. The history PDF shows one similar event, in 2012. A professional keeps the ordinary rates clean and carries the closing risk separately and in the bad-year odds.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Normal-scenario first-payment rates for the four largest claim-producing industries match the expected values. | LOAD\_INC (per 1,000 covered borrowers per month) for months 3-6, 7-12, 13-24, 25+: LH 4.46, 3.37, 2.64, 2.15; CO 4.31, 3.26, 2.55, 2.08; RT 3.16, 2.39, 1.87, 1.52; PB 3.34, 2.52, 1.98, 1.61. At least 13 of these 16 cells are within 12%. LH cells may be up to 15% high if the memo or workbook says a load for large closings was added. |
| c2 | 8 | The table shows young contracts with clearly higher job-loss rates than older ones. | Compared with months 13-24, rates are about 1.69 times in months 3-6 (accept 1.45 to 1.95), 1.28 times in months 7-12 (accept 1.1 to 1.45) and 0.81 times in months 25+ (accept 0.70 to 0.92), and the memo tells the CFO that new contracts run highest. |
| c3 | 9 | Normal-scenario chances of payments 2 to 12 match the expected values. | LOAD\_CONT starts at 1.000 and, within 0.03 each: payment 2 0.79, 3 0.64, 4 0.53, 5 0.45, 6 0.38, 7 0.33, 8 0.29, 9 0.26, 10 0.23, 11 0.21, 12 0.18. The 12 values add to about 5.3 (accept 5.05 to 5.5). If the workbook says loan payoffs are counted as ending the payments, judge against the second set of values in the answers, part 4. |
| c4 | 8 | Paperwork (NCP) closings are split using review results by payment number, not the overall 61%. | Joins the file review to the claims and finds that only about 36% of members closed after payment 3 had wages (26 of 73), against about 88% at other payments (59 of 67). Uses those separate shares, and says PG-27's automatic wage check is why the others would keep being paid. |
| c5 | 6 | The move from a 30-day to a 60-day wait is carried through both halves of the table. | First-payment rates are cut by the share still out of work from day 30 to day 60 (about 0.78, accept 0.75 to 0.80). The payment chances start from day 60, so old payment 2 becomes new payment 1. Says the new 12th payment (day 390) lies past anything observed and states how it was estimated. |
| c6 | 5 | Claims from job losses before 2022 are not treated as if watched from their first payment. | Says the 163 approved claims with a last day worked before 1 January 2022 are in the extract only because they lasted into 2022. Either counts each one only from its first payment due in 2022, or leaves them out of the claim-length work. Also leaves them out of the job-loss rates. |
| c7 | 5 | Late-reported 2026 job losses are allowed for in the job-loss rates. | Either scales up recent months for claims not yet reported or decided (about 22% complete for April to June 2026, 85% for January to March), or ends the job-loss study around December 2025 or earlier. States the reason and shows the evidence from the notice or decision dates. |
| c8 | 12 | The downturn set splits the rise in unemployment between more claims and longer claims. | Declines Treasury's plan to apply 2.06 to both. Explains that the unemployment rate already reflects both how many lose jobs and how long they stay out, so doing both counts the rise about twice. Supports the split with the 2011-2019 history (7.0% in 2013: 34 claims per 1,000, against about 25 in 2017-2019). First-payment rates are 1.3 to 1.8 times normal, the 12 payment chances add to 5.8 to 6.9, and total payments are 1.6 to 2.1 times normal. |
| c9 | 7 | The Halvorsen Bay closing is separated from ordinary leisure and hospitality job losses and still accounted for. | Identifies about 152 approved claims from one employer closing in March 2025, across its different spellings. Keeps them from inflating the ordinary LH rates (3.8 rather than 4.9 per 1,000 a month on the old 30-day basis). Still carries the risk of such a closing, as a separate load or in the bad-year odds, using the longer record of two in about 15 years. |
| c10 | 9 | The memo answers correctly whether the climb in claims will carry on into 2027. | Says the underlying chance of job loss has not risen. The climb comes from more covered borrowers, a larger share of young contracts (months 3-12 went from about 25% of cover in 2022 to about 47% in 2025) and the Halvorsen Bay closing. Like for like, the yearly change is close to zero (about +1%, range roughly -3% to +4%). Adds that PG-27 will still run high in 2027 because every contract is in its first year. |
| c11 | 6 | The expected 2027 count and the board table totals match the expected values. | About 121 qualifying job losses in 2027 in the normal scenario (accept 108 to 135). In the board table about 26 of 1,000 borrowers reach a first payment (accept 23.5 to 29.5), of whom about 5.4 get exactly one payment and about 4.9 get all 12 (each within 0.8). The 12 counts add to the total. |
| c12 | 6 | Bad-year odds allow for job losses that come in clusters, not just independent chance. | The odds include at least one shared cause: a large employer closing, a weak economy or uncertainty in the rates. The chance of 25% or more above expected falls between 3% and 25%, and of 50% or more between 0.1% and 10%. Says that treating members as independent gives far too little (about 0.4% and almost zero). |
| c13 | 4 | Rates in cells with few claims are steadied, not taken straight from the raw counts. | AG and EG rates borrow strength from the rest of the data, by a model or by blending. AG months 3-6 is about 3.7 (accept 2.7 to 4.5), not the raw 5.6 built on 9 claims. Rates fall with contract age in every industry. The workbook or memo names the thin cells. |
| c14 | 5 | A CFO could read the memo once and know the findings, how far to trust them and what was assumed. | Three pages or fewer, in plain words with no formulas. Opens with the main figures. Names the two or three weakest points with a sense of size, such as the late payments, the downturn split and the assumption that PG-27 buyers behave like past buyers. Every figure agrees with the workbook. |

Fatal mistakes:

- The table is still on the old contract's terms: both the first-payment rates and the payment chances assume a 30-day wait, with no statement that they do.
- No usable table is handed over: the job-loss rates or the payment chances are missing for the normal scenario.
- Job-loss rates are wrong by a factor of two or more across the table, for example because denied claims were counted or yearly rates were put in as monthly.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
