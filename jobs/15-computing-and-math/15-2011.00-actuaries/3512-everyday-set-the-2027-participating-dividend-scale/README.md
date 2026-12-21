# Set the 2027 participating dividend scale

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Actuaries](../README.md) › everyday assignment for O\*NET task 3512

> **O\*NET task:** Determine equitable basis for distributing surplus earnings under participating insurance and annuity contracts in mutual companies.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out next year's dividend rates for a mutual life society's older member certificates and write the recommendation to its Dividend Committee. |
|:---|:---|
| Employer (invented) | McKenzie Valley Mutual Life Society, Eugene, OR |
| To hand over | Excel dividend scale workbook and two-page Word recommendation |
| Time a person needs from scratch | **30 hours** (three estimates: 28, 30, 32) |
| Left for a person after the AI | **40 minutes**, so 97.8% of a person's time is saved (three judges: 30 minutes, 40 minutes, 40 minutes) |
| Mistakes that matter | **2**, and 1 harmless slip |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** George Jensen <gjensen@mvmutuallife.org>  
> **To:** Samantha Alvarado <salvarado@mvmutuallife.org>  
> **Date:** Wednesday, July 15, 2026, 11:52 AM  
> **Subject:** FW: 2027 dividend scale for the 28th
>
> Samantha,
>
> Between meetings, so quick. Can you take the 2027 scale start to finish? Maxine's note is below. I need it by Thursday the 23rd so I can read it before it goes out.
>
> Two things back:
>
> 1. The 2027 scale workbook (Excel), same tabs as the 2026 one. Please add the 2026 vs 2027 cost by series on the current in-force, and show how you got to the new factors.
> 2. The recommendation to the Dividend Committee (Word, two pages at most), from me, ready to sign.
>
> Everything is attached: policy, board resolution, last year's workbook, plan values, the experience file and Gerald's June 30 extract. Make sure your setup reproduces the 2026 rates before you change any factors. Gerald loads straight from the rate tabs, so keep the layout.
>
> Thanks, running
>
> George
>
> ---
>
> **From:** Maxine Wheeler <mwheeler@mvmutuallife.org>  
> **To:** George Jensen <gjensen@mvmutuallife.org>  
> **Cc:** Pamela Harvey <pharvey@mvmutuallife.org>  
> **Date:** Tuesday, July 14, 2026, 4:20 PM  
> **Subject:** 2027 dividend scale for the 28th
>
> George,
>
> The Dividend Committee meets Tuesday, July 28 and the 2027 scale is the main item. The board set the amount in June (Resolution 2026-14).
>
> Please send your written recommendation ahead of the meeting. Most of the committee are not actuaries. They will want to know which members go up, which go down and why, and whether the split is fair between the older certificates and the newer ones. Peter in investments tells me yields are up, so if anyone's dividend is going down we will need a plain answer for the lodges.
>
> Maxine Wheeler  
> Chair, Dividend Committee

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Board\_Resolution\_2026-14.pdf](inputs/Board_Resolution_2026-14.pdf) · PDF, 3 KB
- [Dividend\_Policy\_ACT-07.docx](inputs/Dividend_Policy_ACT-07.docx) · Word document, 38 KB
- [Dividend\_Scale\_2026.xlsx](inputs/Dividend_Scale_2026.xlsx) · Excel workbook, 84 KB
- [Par\_Experience\_2025.xlsx](inputs/Par_Experience_2025.xlsx) · Excel workbook, 15 KB
- [Par\_Inforce\_20260630.csv](inputs/Par_Inforce_20260630.csv) · CSV table, 801 KB
- [Par\_Inforce\_Layout.txt](inputs/Par_Inforce_Layout.txt) · text, 2 KB
- [Par\_Plan\_Values.xlsx](inputs/Par_Plan_Values.xlsx) · Excel workbook, 162 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Dividend\_Recommendation\_2027.docx](output/Dividend_Recommendation_2027.docx) · Word document, 40 KB
- [Dividend\_Scale\_2027.xlsx](output/Dividend_Scale_2027.xlsx) · Excel workbook, 107 KB

Dividend\_Recommendation\_2027.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Dividend_Recommendation_2027.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Dividend_Recommendation_2027.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> George,
>
> The 2027 scale workbook and the two-page recommendation to the Dividend Committee are ready for you to read. The scale costs \$1,627,911, against the \$1,631,000 the Board made available. It follows ACT-07 with no departures.
>
> My setup reproduced every 2026 rate, per-certificate amount and check certificate to the cent before I changed any factors. I also recalculated the 2027 total separately from the finished rate tabs, and it agrees.
>
> | Series | 2026 scale continued | 2027 scale | Change |
> |---|---|---|---|
> | 66 | \$625,638 | \$596,699 | −4.6% |
> | 89 | \$376,609 | \$348,879 | −7.4% |
> | 98 | \$660,342 | \$682,333 | +3.3% |
> | **Total** | **\$1,662,589** | **\$1,627,911** | **−2.1%** |
>
> **Points you may be asked about**
> - **The 2026 scale can't continue.** It would cost \$31,589 more than the Board made available.
> - **Yields are up, but the older series still fall.** The balancing charge rises from 4 to 10 basis points, mainly because \$99,000 less is available than for 2026. At last year's amount the charge would be 1 basis point and Series 66 would be about level. The memo says this plainly, so check you are comfortable with it.
> - **Series 89 tobacco certificates fare worst.** Their average dividend falls from \$22 to \$14, and 294 of the 414 will receive nothing.
> - **20-Payment certificates issued in 2006 will drop sharply.** There are 157, and their average dividend goes from \$185 to \$75. Their premiums are finished, so the new scale isn't the cause.
>
> **For Gerald**
> - The rate tabs keep the same cells and layout, and hold values.
> - The extract still shows 75 of those 2006 certificates as premium-paying. The 2027 load must use the paid-up per-certificate amount for all 157.
> - I added one check certificate (J) to test a 20-Payment certificate that is still paying premiums.
>
> **Before you sign**
> - I dated the memo July 23 and used the title Chief Actuary, taken from the policy. It has no actuarial qualification statement; add one if you normally do.
> - The 2026 Summary says it is based on June 30, 2025 in-force, which I wasn't given. Yet this year's extract at 2026 rates, with no persistency factor, matches it to the dollar. That is closer than I'd expect from two different dates. It doesn't affect 2027, but you may know why.
>
> The workbook has four added tabs at the end: cost comparison, factor derivation, rates rebuilt by formula, and checks. If you change a factor, the rates and projection have to be rerun because they won't update on their own.
>
> Samantha
>
> Files are in output/:
> - Dividend_Scale_2027.xlsx
> - Dividend_Recommendation_2027.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 40 minutes | 2 | 1 |
| Without it | 33 minutes | 2 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **28 minutes**. The rates, total cost and Board limit check out when recalculated, so the scale can be approved. But the memo misstates who sees big drops and who goes up, which the committee chair specifically asked about.
  - Correct the memo's claim that only one group sees a large drop: name the roughly 154 certificates reaching the 80-and-over band, give their figures, and explain why. (20 minutes)
  - Say beside "nobody goes up" that, against their last dividend, 1,354 Series 66 and 13 Series 89 certificates will actually rise. (8 minutes)
- **33 minutes** (counts). The rates, costs and limit check are sound and can be loaded. But the committee asked who goes down and why, and the memo wrongly says only one group drops sharply, so lodges would be caught out.
  - Correct the claim that only one group sees a large drop: name the roughly 154 certificates reaching the 80-and-over band, give their average fall, and explain it. (25 minutes)
  - Say beside "nobody goes up" that, against their last dividend, 1,354 Series 66 and 13 Series 89 certificates will actually see an increase. (8 minutes)
- **45 minutes**. The new rates, total cost and workbook hold up and follow the policy. But the memo wrongly tells the committee only one group faces a large drop, which would leave lodges unprepared for complaints from older members.
  - Correct the memo's claim that only one group sees a large drop: add the roughly 154 certificates moving into the 80-and-over death-rate band, with amounts and reason. (35 minutes)
  - Say beside "nobody goes up" that, against their last dividend, 1,354 Series 66 and 13 Series 89 certificates will actually rise. (10 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The memo says only one group will see a large drop from its last dividend. A second group of about 154 certificates, moving into the 80-and-over death-rate band, falls from about \$275 to \$203 on average, some by over \$400. It is neither named nor explained. *(missing)*
2. The memo headlines "nobody goes up" for Series 66 and 89, which is true only against keeping the old scale. Against the last dividend, which it says members will use, 1,354 Series 66 and 13 Series 89 certificates rise. The memo never says so. *(reasoning or advice)*

Slips that would do no harm:

1. The memo says all 157 holders of 2006 20-Payment certificates have made their last premium payment. At the July 23 memo date, some who pay monthly, quarterly or half-yearly still owe instalments before their 2026 anniversary. The 2027 dividend calculation is unaffected. *(fact or figure)*

The verdict: The 2027 rates, costs and balancing to the Board's limit are correct and well documented. The memo falls short on who goes up and down: it misses a group turning 80 with large drops and hides that many Series 66 members will see increases.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | about the same | better |
| Clarity | about the same | better | about the same |
| Finish | better | better | about the same |
| What it does best | The factors, rates and cost follow the policy, reproduce 2026 first, and correctly treat the 157 certificates whose premiums have ended. | The 2027 scale is right: projected cost recomputes to \$1,627,911, the rate-tab layout is unchanged, and every new factor is traced step by step. | The factors, balancing charge and projected cost follow the policy correctly, reproduce the 2026 rates first, and are fully traceable in the workbook. |
| What holds it back | The memo wrongly says only one group drops sharply from its last dividend, missing about 154 certificates moving into the 80-and-over band. | The memo says only one group sees a large drop from its last dividend, missing about 154 certificates entering the 80-and-over band. | The memo says only one group faces a large drop from its last dividend, missing about 154 certificates entering the 80-and-over band. |
| Why this grade | The scale is right, fits the Board's limit and can be loaded. The memo answers the chair's questions in two pages. Two statements about changes from last year's dividend need correcting, but the recommendation stands. | The rates, total cost and policy steps are correct, and the two-page memo answers the chair's questions plainly. Two statements about changes from last year's dividend need correcting before signing, but the recommendation itself stands. | The scale is right, fits the Board's limit and handles the paid-up certificates many would miss. The memo answers the chair plainly. Two statements about members' last dividends need correcting before signature, but the scale itself stands. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **30 minutes**. The scale, rates and cost are sound and within the Board's limit. But the memo George signs wrongly tells the committee only one group drops sharply, on the very question the Chair asked for the lodges.
  - Correct the memo's claim that only one group sees a large drop: add the roughly 150 certificates reaching age 80, with their average and largest falls and the reason. (20 minutes)
  - Beside "nobody goes up", say that against their last dividend 1,354 Series 66 members rise, and give the largest falls, \$225 and \$470. (10 minutes)
- **40 minutes** (counts). The rates, total cost and method are sound and can go forward. But the committee asked who goes down and why, and the signed memo wrongly says only one group drops sharply, which members' own statements would contradict.
  - Correct the statement that only one group faces a large drop; add the roughly 150 certificates reaching age 80, with their average and largest falls and the reason. (25 minutes)
  - Beside "nobody goes up", say that 1,354 Series 66 members will rise against their last dividend, and give the larger falls of \$225 and \$470 on that basis. (15 minutes)
- **40 minutes**. The scale, rates and cost are sound and within the Board's limit. But the memo wrongly tells the committee only one group drops sharply, when it asked who goes down and must answer members.
  - Correct the memo's claim that only one group drops sharply: add the roughly 150 certificates reaching age 80, their average fall from \$274 to \$203, and the reason. (25 minutes)
  - Beside "nobody goes up", state the results against members' last dividend: 1,354 Series 66 members rise, and the largest falls are \$225 and \$470. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The memo says only one group will see a large drop from their last dividend. About 150 other certificates reaching age 80 also fall sharply, from about \$274 to \$203 on average and some by over \$400. They are never mentioned. *(fact or figure)*
2. The memo headlines that nobody in Series 66 or 89 goes up, which holds only against a hypothetical continued 2026 scale. Against their last dividend, 1,354 Series 66 members rise and the largest falls are \$225 and \$470, not \$115 and \$112. *(missing)*

Slips that would do no harm:

1. The memo says all 157 holders of 2006 20-Payment certificates have made their last premium payment. About 22 who pay by instalments still owe one after the memo date. Premiums will be finished before the 2027 dividend, so no figures change. *(fact or figure)*

The verdict: The 2027 rates, factors and costs are correct, follow the policy and fit the Board's limit. The committee memo is clear, but it misdescribes what members will see against their last dividend: it misses a group with large drops and many older certificates that rise.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | about the same |
| Finish | about the same | better | about the same |
| What it does best | The scale follows the policy step by step, reproduces last year's rates to the cent, and fits the Board's amount with the smallest allowed charge. | The 2027 scale follows the policy, reproduces 2026 exactly, fits the Board's amount and shows every factor's derivation in a loadable workbook. | The scale follows policy, reproduces 2026 rates to the cent, catches the 2006 paid-up certificates, and lands within the Board's limit with full derivation. |
| What holds it back | The memo says only one group drops sharply from its last dividend, missing about 150 certificates reaching age 80 that also fall hard. | The memo wrongly says only one group drops sharply from its last dividend, missing about 150 members reaching age 80. | The memo says only one group drops sharply from its last dividend, missing about 150 members reaching 80, and its "nobody goes up" headline could mislead lodges. |
| Why this grade | The rates and total cost are sound, checked and ready to load, and the memo answers the committee's questions plainly. One paragraph on who sees big drops needs correcting, but the recommendation stands. | The rates, cost and Board limit are right, and a hidden trap on finished-premium certificates was caught. The memo answers the Chair plainly in two pages. One sentence about who drops sharply needs correcting before signature. | The rates, cost and balancing are right and traceable, and the two-page memo answers the chair's questions plainly. One paragraph on members' actual year-to-year changes needs correcting, but the scale itself can be approved and loaded. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the ACT-07 formula from the plan values: all 2026 base rates, paid-up rates and per-certificate amounts reproduce to the cent
- Rederived the 2027 factors (earned rates, 15 mortality ratios, unit costs, persistency) from the experience file: all match
- Recalculated all 2027 rate tabs, PaidUp, per-certificate amounts and 10 check certificates: no differences
- Ran the certificate-by-certificate projection on the June 30 extract: \$1,627,911 in total, and all three series match
- Tested balancing charges of 0 to 12 basis points: 9 costs \$1,638,217 and 10 costs \$1,627,911, so 10 is the smallest that fits
- Recalculated the 2026 scale continued (\$1,662,589), the step-by-step cost table and the \$1,730,000 what-if: all match
- Recounted members up, down and unchanged against the 2026 scale continued, with averages, medians and largest losses: memo figures match
- Compared each certificate's 2027 dividend with its actual 2026 anniversary dividend: totals match workbook Table D, but the memo's account of who sees large drops is wrong
- Checked the workbook layout against 2026 and looked for error values: rate tabs keep the same cells and there are no errors
- Viewed both memo pages: two pages, readable, with a signature line

Inspector 2:

- Rebuilt the policy section 3 formula from the plan values: all 11,388 non-blank 2026 rates reproduced to the cent.
- Re-derived the 2027 factors (interest, 15 mortality ratios, expense 47.24 / 22.70 / 4.4%, persistency): all agree.
- Recomputed all 11,312 non-blank 2027 rates on the base tabs and PaidUp: no differences. Per-certificate amounts agree.
- Ran the projection certificate by certificate on the extract: \$1,627,911 at 10 bp and \$1,638,217 at 9 bp, so 10 bp is the smallest charge that fits.
- 2026 scale continued: \$1,662,589 in total, and each series agrees. The step-by-step cost movement in Table 2 agrees.
- Extract control totals agree, with no duplicate certificates. Rate ages and premiums rebuild exactly.
- Up, down and no-change counts, averages, medians, largest losses and zero-dividend counts in the memo and Cost\_26v27 all reproduce.
- 2006 20-Payment certificates: 157, average \$184.90 to \$74.55, average premium \$743. Using extract status would add about \$7,500 and push the charge to 11 bp. Confirmed.
- Compared the layout with the 2026 workbook: same tabs, cell positions and number formats. The new blanks on the rate tabs are ages past 100.
- The memo is two pages and legible, and it covers the items policy section 10 requires.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Three-year average net earned rates (2I/(A+B-I), 2023-2025): Series 66 4.77%, Series 89 5.01%, Series 98 4.64%. Less 0.30% contribution to surplus, before balancing: 4.47%, 4.71%, 4.34%.
   - The work **agrees**
2. Mortality ratios (under 65 / 65-79 / 80+), credibility sqrt(deaths/1,082) against the 2026 ratios: Series 66 63/68/80%; Series 89 non-tobacco 58/64/81%, tobacco 119/126/109%; Series 98 non-tobacco 55/62/79%, tobacco 115/121/109%.
   - The work **agrees**
3. 2027 expenses: \$47.24 per premium-paying certificate, \$22.70 per paid-up or reduced paid-up certificate (2025 unit costs x 1.03^2), 4.4% of gross premium. Investment, lodge and system conversion costs are left out.
   - The work **agrees**
4. Before balancing, projected 2027 anniversary dividends are about \$1,731,967 against \$1,631,000 available, so a balancing charge is needed. The smallest whole charge is 0.10% (at 0.09% the cost is about \$1,638,217, over the limit).
   - The work **agrees**
5. Final 2027 dividend interest rates: Series 66 4.37% (2026: 4.41%), Series 89 4.61% (4.66%), Series 98 4.24% (4.19%).
   - The work **agrees**
6. Projected 2027 cost by series after persistency of 93.9%, 95.5% and 96.3%: Series 66 about \$596,698, Series 89 \$348,879, Series 98 \$682,333, total \$1,627,911, leaving about \$3,089 unallocated.
   - The work **agrees**
7. Continuing the 2026 factors on the same in-force would cost about \$1,662,589 (Series 66 \$625,638, Series 89 \$376,609, Series 98 \$660,342), over the amount available. Change under the new scale: Series 66 -4.6%, Series 89 -7.4%, Series 98 +3.3%, total -2.1%.
   - The work **agrees**
8. 2027 per-certificate amounts, premium-paying: Series 66 -39.33, Series 89 -29.42, Series 98 -19.35; paid-up: -23.69, -23.75, -23.66.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
