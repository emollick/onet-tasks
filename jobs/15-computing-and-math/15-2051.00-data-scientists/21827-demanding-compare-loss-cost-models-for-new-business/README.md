# Compare loss cost models for new-business quotes

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Data Scientists](../README.md) › demanding assignment for O\*NET task 21827

> **O\*NET task:** Compare models using statistical performance metrics, such as loss functions or proportion of explained variance.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Compare five pet insurance claim-cost models on held-out data and tell the pricing committee which one should price new customers, and how certain that is. |
|:---|:---|
| Employer (invented) | Salmon Bay Pet Insurance Company, Seattle, WA |
| To hand over | Word memo of up to three pages, Excel scorecard and the code used |
| Time a person needs from scratch | **27 hours** (three estimates: 26, 27, 28) |
| Left for a person after the AI | **60 minutes**, so 96.3% of a person's time is saved (three judges: 45 minutes, 60 minutes, 70 minutes) |
| Mistakes that matter | **2**, and 2 harmless slips |
| The AI worked for | 20 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Adaeze Gordon <adaeze.gordon@salmonbaypet.com>  
> **To:** Maxine Greene <maxine.greene@salmonbaypet.com>  
> **Date:** Tuesday, October 13, 2026, 10:52 AM  
> **Subject:** Loss cost model comparison for Pricing Committee, need by Monday
>
> Maxine,
>
> Between meetings, so this is quick. Pricing Committee meets Thursday the 22nd and Julie Goldberg wants one answer from us: which loss cost model goes into the new-business quote engine in January.
>
> There are five in the running. The current plan, Tuan's two GLMs, Samuel's GBM, and the Larkmoor index. They have all been scored on HO-26, our holdout. Dylan started a scorecard before he moved over to Claims and you should have his draft. Samuel has been telling people it's the GBM. I need you to do the comparison and tell me which is best for this use, by how much, and how sure we are.
>
> Two things will come up in the room:
>
> - Terry Walsh has read the Larkmoor PDF. They quote an R² of 0.68 and ours are in the single digits. He'll ask why we don't just buy theirs. I need an answer he'll accept.
> - Amanda Jones will ask how far off each model's overall level is.
>
> Please send me:
>
> 1. A memo, Word, three pages at most. It's addressed to the committee from me, so they need to be able to follow it. Answer first.
> 2. An Excel scorecard that replaces Dylan's, with the numbers behind the memo.
> 3. The code you ran, so Tuan can rerun it.
>
> It's a comparison, not a rebuild. Nobody is refitting anything before the 22nd, so work with the scores you have. If something can't be settled from this data, say so.
>
> Everything is in the folder: HO-26 and its readme, the score files, the model cards, the Larkmoor PDF, Amanda's note on how a model gets into the engine, the paid development table and Dylan's draft.
>
> Monday the 19th by noon, please. I'm in budget reviews until Friday and slow on email.
>
> Thanks,  
> Adaeze

Files that came with it ([all of them as text](inputs-as-text.md)):

- [HO26\_README.txt](inputs/HO26_README.txt) · text, 2 KB
- [HO26\_pets.csv.gz](inputs/HO26_pets.csv.gz) · GZ file, 493 KB
- [HO26\_rows.csv.gz](inputs/HO26_rows.csv.gz) · GZ file, 978 KB
- [HO26\_scorecard\_DRAFT\_0929.xlsx](inputs/HO26_scorecard_DRAFT_0929.xlsx) · Excel workbook, 24 KB
- [Larkmoor\_VCI42\_validation\_summary.pdf](inputs/Larkmoor_VCI42_validation_summary.pdf) · PDF, 79 KB
- [Loss\_cost\_model\_cards\_rev4.docx](inputs/Loss_cost_model_cards_rev4.docx) · Word document, 39 KB
- [PA-2026-118\_rate\_engine\_note.docx](inputs/PA-2026-118_rate_engine_note.docx) · Word document, 38 KB
- [paid\_development\_2026-08.xlsx](inputs/paid_development_2026-08.xlsx) · Excel workbook, 32 KB
- [scores\_gbm\_v7.csv.gz](inputs/scores_gbm_v7.csv.gz) · GZ file, 512 KB
- [scores\_glm.csv.gz](inputs/scores_glm.csv.gz) · GZ file, 1.2 MB
- [scores\_larkmoor\_vci42.csv.gz](inputs/scores_larkmoor_vci42.csv.gz) · GZ file, 442 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [code/build\_scorecard.py](output/code/build_scorecard.py) · Python code, 25 KB
- [code/loss\_cost\_comparison.py](output/code/loss_cost_comparison.py) · Python code, 20 KB
- [code/README.txt](output/code/README.txt) · text, 1 KB
- [loss\_cost\_memo.docx](output/loss_cost_memo.docx) · Word document, 131 KB
- [loss\_cost\_scorecard.xlsx](output/loss_cost_scorecard.xlsx) · Excel workbook, 133 KB

loss\_cost\_memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="loss_cost_memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="loss_cost_memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Adaeze,
>
> I've done the committee memo (three pages, from you), the Excel scorecard that replaces Dylan's, and the code for Tuan to rerun.
>
> **The answer is FS-26, Tuan's frequency and severity pair.** It needs one correction to turn its output into average dollars, but no refit.
>
> - **By how much:** I tested on 24,856 customers enrolled since October, whom no model had seen. The ranking score measures how well a model sorts pets by cost; 0 is chance.
>
> | Model | Ranking score |
> |---|---|
> | FS-26 | 0.334 |
> | Larkmoor | 0.308 |
> | GBM | 0.301 |
> | TWD-26 | 0.296 |
> | Current plan | 0.279 |
>
> - **How sure:** FS-26 came first in all 2,000 random redraws of the pets. Its lead over Larkmoor is between 0.012 and 0.043. Second place is too close to call.
>
> **Samuel should hear this before Thursday.** The GBM led Dylan's draft for two reasons that don't hold at a quote:
> - It uses claims history, which a new customer doesn't have and the quote call doesn't send.
> - It was partly fitted on the July to September test data.
>
> It looks strongest on renewals, though that still needs a clean test.
>
> **Terry:** Larkmoor's 0.68 is for averages of large groups of pets; ours are for one pet at a time. By Larkmoor's method on our data, FS-26 gets 0.93 and Larkmoor 0.75. He could point out that on new customers one pet at a time, Larkmoor is slightly ahead (1.5% to 1.0%). That gap is within chance, and the memo says so.
>
> **Amanda:** this is what each model predicts per \$1 of actual claims. Larkmoor is an index, so it has no dollar level.
>
> | Model | Whole book | New customers |
> |---|---|---|
> | FS-26 | \$0.89 | \$0.98 |
> | GBM | \$0.87 | \$0.65 |
> | TWD-26 | \$1.01 | \$1.13 |
> | Current plan | \$0.44 | \$0.58 |
>
> The memo suggests she set the base loss cost on first-term business. That is my suggestion, so please check it with her first.
>
> **For Tuan, before November 6:**
> - **Correction:** build it into the factor tables. Without it, FS-26's lead over Larkmoor is no longer clear.
> - **Older pets:** for new pets aged nine and over, claims are running at about 67% of what FS-26 predicts.
> - **Age steps:** a dog's predicted cost jumps about 47% at its fifth birthday, so the steps need smoothing.
>
> **What the data can't settle:**
> - how new customers perform over a full first year
> - whether a GBM without claims history would do better
> - results for Idaho, Nevada and Utah
> - 2027 cost levels
>
> Larkmoor's price wasn't in the folder, so I haven't compared cost.
>
> Files are in output/:
> - loss_cost_memo.docx
> - loss_cost_scorecard.xlsx
> - code/loss_cost_comparison.py
> - code/build_scorecard.py
> - code/README.txt

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 60 minutes | 2 | 2 |
| Without it | 62 minutes | 3 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **50 minutes**. The recommendation is sound, well tested and the code reruns. But the answer on overall level, which Amanda will ask about, contains a wrong warning that could mislead price setting, and one explanation for Terry is wrong.
  - Correct the overall-level section: remove the warning that quotes would run 4% to 10% too high, and say new-customer figures mostly reflect cheap early months, giving full-first-year figures. (35 minutes)
  - Correct the reason given for Larkmoor's lead on single pets, in memo and workbook: the recommended model predicts too much for older new pets, not a few huge claims. (15 minutes)
- **62 minutes** (counts). The model choice is well tested and the code reruns. But the answer on overall price level, which the committee will ask about, misleads and could leave quotes set too low. One reply about Larkmoor gives the wrong cause.
  - State that the new-customer overall levels cover mostly the cheap first months, and give each model's estimated level over a full first year, in memo and workbook. (35 minutes)
  - Withdraw the warning that a whole-book base cost makes quotes 4% to 10% too high, and reword the advice to Actuarial, in memo and workbook. (15 minutes)
  - Correct why Larkmoor leads on single new pets: the chosen model predicts too much for pets aged nine and over, not a few very large claims. (12 minutes)
- **85 minutes**. The choice of FS-26 is sound, well tested and clearly explained. But the section on overall price level would steer the pricing actuary towards setting quotes about a tenth too low, and one answer about Larkmoor is wrong.
  - Remove the advice that a whole-book base would make FS-26 quotes 4% to 10% too high; over a full 12-month quote it is about right. Correct the matching workbook and code notes. (25 minutes)
  - Restate each model's level on new customers for a full first year (FS-26 about 0.87 to 0.90, not 0.98), or label the figures clearly as mostly the cheap first three months. (40 minutes)
  - Correct the reason given for Larkmoor's lead on single pets: FS-26 predicts too much for new pets aged nine and over, not a few very large claims. (20 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The memo warns that setting the base cost on the whole book would make FS-26 quotes 4% to 10% too high. Over the full 12 months a quote covers, the whole-book base is about right. *(reasoning or advice)*
2. The memo gives FS-26's level on new customers as 0.98 without saying it covers mostly their cheap first three months. Over a full first year it is about 0.87 to 0.90, and the other models also drop. *(missing)*
3. The memo says a few very large claims explain Larkmoor's lead when predicting single pets. Limiting those claims widens the lead. The real cause is FS-26 predicting too much for new pets aged nine and over. *(reasoning or advice)*

Slips that would do no harm:

1. The workbook says the old draft's column of owner-reported fit held five different measures. It held four, because the current plan was marked 'n/a'. *(fact or figure)*

The verdict: The work picks the right model, FS-26, with a fair test, clear writing and code that reproduces every number. Its advice on overall price level is wrong, because it treats new customers' cheap first months as a full year, and one answer about Larkmoor gives the wrong cause.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | about the same |
| What it does best | It tests every model as the quote engine would use it, on customers none had seen, and reaches a well-supported choice of FS-26. | It tests every model as the quote engine would use it, finds the needed average-claim correction, and gives one clear, well-supported winner. | It tests every model exactly as the quote engine would use it, on customers none had seen, so the recommendation of FS-26 holds up. |
| What holds it back | The overall-level answer for Amanda presents 0.98 without saying it rests on mostly cheap early months, so its base-cost warning is wrong. | The overall-level section presents 0.98 without saying it reflects cheap early months, so its warning about a whole-book base is misleading. | The overall-level advice rests on new customers' cheap early months, so the 0.98 figure and the 4% to 10% overpricing warning mislead Actuarial. |
| Why this grade | It picks the right model and catches traps most analysts would partly miss: leaked test data, missing claims history, median-versus-average dollars. The code reruns. The level and large-claims errors need fixing but do not change the decision. | It picks the right model, explains fairly why the popular one and the vendor's fall short, and its code reruns cleanly. The errors affect side advice on overall level, not the decision. Most professionals would miss more. | It picks the right model, catches the GBM's unfair advantage and FS-26's missing correction, and answers Terry convincingly. The advice on overall level needs fixing, but the choice stands and most professionals would miss more. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **45 minutes**. The recommendation is sound, well tested and the code reruns. But the memo's answers to the two questions expected in the room include a misleading price-level figure and a wrong explanation of Larkmoor's edge.
  - Correct the overall-level section: show FS-26's full-year multiplier of roughly 1.09 to 1.17, say 1.02 reflects cheap early quarters, and drop the 4% to 10% overcharge claim. (25 minutes)
  - Rewrite the single-pet accuracy passage in memo and message: FS-26 is last of five on new customers, older pets are the cause, and gaps both ways are within chance. (20 minutes)
- **60 minutes** (counts). The choice of FS-26 is well supported and the comparison is sound. But the pricing-level advice could leave new quotes too low, and one explanation prepared for a known sceptic is wrong and leaves out an awkward result.
  - Correct the new-customer price-level advice: the 1.02 multiplier reflects cheap early months; a full year needs roughly 1.09 to 1.17, so drop the '4% to 10% too high' claim. (35 minutes)
  - Rewrite the answer for Terry on single-pet accuracy: FS-26 is last of five on new customers, older pets are the cause rather than huge claims, and both gaps are within chance. (25 minutes)
- **70 minutes**. The recommendation is sound and well tested. But two answers the committee will press on, the overall dollar level and the Larkmoor comparison, contain a misleading figure, a wrong explanation and one-sided reporting.
  - Correct the advice on FS-26's overall dollar level: new customers need roughly 1.09 to 1.17 over a full year, not 1.02, and drop the '4% to 10% too high' warning. (35 minutes)
  - Replace the wrong reason given for Larkmoor's better one-pet score on new customers: FS-26 predicts too much for pets aged nine and over, not a few huge claims. (15 minutes)
  - Tell the committee that FS-26 scores lowest of all five on one-pet R² for new customers, with differences within chance, and why that does not change the choice. (10 minutes)
  - Add that FS-26's 2.9% against Larkmoor's 2.2% is also within chance, and note the GBM's higher whole-book figures and why they do not count. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The memo says FS-26 needs only a 1.02 multiplier on new customers and a whole-book base would overcharge by up to 10%. That rests mostly on cheap first quarters. Over a full year the multiplier is about 1.09 to 1.17, near the whole-book 1.12. *(reasoning or advice)*
2. The memo tells the committee a few very large claims explain Larkmoor's higher one-pet R² on new customers. Limiting or removing those claims widens Larkmoor's lead. The real cause is FS-26 predicting too much for pets aged nine and over. *(reasoning or advice)*

Slips that would do no harm:

1. The memo and message mention only Larkmoor beating FS-26 on one-pet R² for new customers. FS-26 is actually last of all five, below today's plan, and the GBM's higher whole-book figures are left out. Only the workbook shows this. *(missing)*
2. The memo presents FS-26's 2.9% against Larkmoor's 2.2% one-pet R² as a real lead. The workbook's range for that gap includes zero, but the memo gives the 'within chance' warning only where Larkmoor wins. *(reasoning or advice)*

The verdict: The work picks the right model, tests it fairly as a quote engine would use it, and its code reruns cleanly. But its new-customer price-level advice rests on unusually cheap early months, and its explanation of Larkmoor's one-pet lead is wrong.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 4 |
| Accuracy | better | better | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It tests every model as the quote engine would use it, exposing the GBM's unfair advantages and correcting FS-26's median-claim output. | It tests every model as the quote engine would use it, exposing the GBM's unfair advantages and correcting FS-26's median-based output. | It tests every model as the quote engine would use it, exposing the GBM's unfair advantages and fixing FS-26's median-claim problem. |
| What holds it back | The new-customer level of 1.02 rests on cheap early quarters, so the warning about overcharging on a whole-book base is overstated. | The new-customer multiplier of 1.02 rests on cheap early quarters, so the memo's advice to Amanda on the base level is misleading. | The 1.02 new-customer multiplier rests on cheap early quarters, so the overall-level advice to Amanda and the committee is misleading. |
| Why this grade | It picks a well-supported winner, says by how much and how surely, and answers Terry and Amanda. The code reruns. Two side explanations are wrong, but neither changes the choice, and Actuarial sets the base separately. | It picks the right model, shows by how much and how surely, and avoids traps many analysts would miss. The pricing-level advice and one Larkmoor explanation are wrong, but neither changes the decision. | The recommendation is right, well tested and clearly explained, avoiding traps many would miss. However, the pricing-level advice and one explanation about Larkmoor are wrong and need correcting before the meeting; neither changes the choice. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Reran loss\_cost\_comparison.py on inputs/: it finished in about 1 minute and reproduced every figure in the workbook to rounding.
- Checked score conversions against the model cards and PA-2026-118 (monthly x12, lognormal mean correction, GBM divided by exposure, plan factors, NB-2023 fallback, quote-time freeze): correct.
- Checked main ranking scores, leads and ranges: FS-26 0.334, Larkmoor 0.308, GBM 0.301, TWD-26 0.296, current plan 0.279. All match the memo and the choice of FS-26 holds.
- Bootstrapped second place: the Larkmoor/GBM/TWD-26 gaps all span zero, so 'not settled' is right.
- Checked claims development factors and the 6.3% / 11.5% uplifts: correct.
- Checked GBM claims (tuning-fold leakage, 0.47 vs 0.30, 0.347 vs 0.301, renewal 0.53 vs 0.41, all renewal pets in the fitting fold): correct.
- Checked the age step at a dog's fifth birthday: 47% for FS-26 and 28% for the current plan, as stated.
- Split the new-customer level by policy quarter: FS-26 is 1.09 in quarter 1 and 0.80 in quarter 2, so the blended 0.98 does not represent a 12-month term.
- Tested the memo's explanation of Larkmoor's higher one-pet R² by capping and removing large claims: the gap widens, so the explanation fails.
- Viewed the memo pages and workbook pages: readable, three pages, chart matches its table.

Inspector 2:

- Reran loss\_cost\_comparison.py on inputs/: it finished in about 1 minute, and every cell of the regenerated workbook matches the submitted scorecard.
- Score conversions checked against the model cards, Larkmoor PDF and rate engine note (monthly x12, lognormal mean correction, GBM exposure, plan factors, designer-cross fallback, frozen score at quote): all correct.
- FS-26 as the pick, the Gini table, lead ranges and 2,000-of-2,000 claim: reproduced. Gaps between Larkmoor, GBM and TWD-26 all have 95% ranges that include 0, as the memo says.
- GBM leakage, claims-history effect and renewal figures (0.47/0.30, 0.347/0.301, 0.53/0.41): reproduced. All 6,310 renewal pets had a Jul-Sep 2025 row.
- Age step at a dog's fifth birthday: median +47% for FS-26 and +28% for the current plan, as stated.
- Level table split by policy quarter: FS-26 predicts \$1.09 per \$1 in quarter 1 and \$0.80 in quarter 2, so the memo's 0.98 does not represent a 12-month term.
- Memo's reason for Larkmoor's one-pet R2 lead, tested by capping claims and by dropping pets aged 9+: the stated reason fails.
- Draft scorecard figures, development factors, dates, names and plan factors checked against inputs: match. Memo is three pages and all three deliverables are present.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. WHICH MODEL: FS-26. Model letters: A = current plan NB-2023, B = TWD-26, C = FS-26, D = GBM v7, E = Larkmoor VCI 4.2.
   - The work **agrees**
2. HOW THE ANNUAL PREDICTIONS ARE BUILT: A = inc\_lc\_mo × 12. B = twd\_pp. C = fs\_freq × exp(fs\_sev\_ln + sd²/2), sd by species and age band. D = gbm\_exp\_paid / exposure\_yrs. E = vci × deductible factor × reimbursement factor. Actual = paid\_usd / exposure\_yrs. Weight = exposure\_yrs × pet\_wt. Each model is multiplied by (weighted actual mean / weighted predicted mean) on the rows being scored. The metric is Tweedie deviance explained against a single overall mean, power 1.5 unless stated. Figures are percent.
   - The work **agrees**
3. ALL MODELS ON ALL PETS (A / B / C / D):<br>Whole HO-26, 107,791 rows: 6.0 / 8.2 / 9.9 / 18.7.<br>July to September 2025 starts, 24,881 rows (in the GBM refit): 6.0 / 8.0 / 9.4 / 24.9.<br>October 2025 onward ("clean"), 82,910 rows: 6.0 / 8.3 / 10.1 / 16.0.<br>Clean renewals (term 2 and later), 21,011 rows: 6.4 / 8.8 / 10.7 / 18.5.<br>Clean first term, all quarters, 61,899 rows: 4.6 / 6.0 / 7.6 / 10.5. This is the trap: the GBM still seems to win.<br>Clean at quote (term 1, quarter 1), 24,856 rows: 4.3 / 4.5 / 6.5 / 5.4. This is the main result.<br>GBM first-quarter score carried forward, pets enrolled October 2025 or later, 36,416 rows: 4.3 / 4.9 / 6.4 / 5.4.<br>Same, pets enrolled July 2025 or later, scored only on rows from October, 57,479 rows: 4.4 / 5.1 / 6.4 / 5.2. (Slightly generous to the GBM, whose refit saw the first quarter of the July to September pets.)<br>FS-26 without the correction, at quote: 6.2. On all clean rows: 9.2 in place of 10.1.
   - The work **agrees**
4. OTHER POWERS, at quote (A / B / C / D): 1.2: 4.8 / 5.0 / 7.2 / 6.2. 1.35: 4.7 / 5.0 / 7.1 / 6.0. 1.7: 3.1 / 3.4 / 4.8 / 4.0. 1.9: 1.3 / 1.4 / 1.9 / 1.6. FS-26 is first at all of them.
   - The work **agrees**
5. 95% INTERVALS, paired bootstrap by pet, at quote, in points of deviance explained: C minus D +0.3 to +1.8. C minus B +1.4 to +2.4. C minus A +1.3 to +3.3. D minus B about 0.0 to +1.7. On matched rows: C minus E +0.1 to +2.0, E minus D -1.1 to +1.0, E minus B +0.1 to +1.7. With scores carried forward (36,416 rows), C minus D is +0.3 to +1.7. Intervals vary by about 0.1 to 0.2 with the random seed. Normal-theory intervals by pet are acceptable. First-quarter rows have one row per pet, so resampling rows there is the same as resampling pets.
   - The work **agrees**
6. MATCHED ROWS ONLY, at quote, 22,898 rows (A / B / C / D / E): 4.5 / 4.8 / 6.8 / 5.7 / 5.7. Without plan factors E is 5.0. Across all matched rows (99,135): 6.3 / 8.7 / 10.4 / 19.0 / 8.1. If unmatched pets fall back to the current plan, Larkmoor scores about 5.4 on all at-quote rows. Unmatched share: 8.0% of rows, 7.9% at quote, all designer crosses.
   - The work **agrees**
7. LARGE CLAIMS, paid capped at \$10,000 a row, at quote: 4.2 / 4.2 / 6.1 / 5.1, with C minus D +0.3 to +1.8. Capped at \$5,000: 4.1 / 3.9 / 5.6 / 4.8.
   - The work **agrees**
8. POLICY-LEVEL R² (scaled), at quote: A 1.2, B 1.1, C 1.3, D 1.4. These are tiny for every model and unstable, which is normal for single-pet claims. On matched at-quote rows E is 1.6, and on all matched rows 2.2. Gini at quote: 0.275 / 0.282 / 0.329 / 0.296.
   - The work **agrees**
9. CELL-LEVEL R² (breed × age band, matched rows, weighted, all models scaled). All HO-26 with at least 25 sample pet-years per cell, 174 cells: A 0.40, B 0.70, C 0.83, D 0.89, E 0.66. With at least 100: 0.54 / 0.81 / 0.93 / 0.94 / 0.75. October onward with at least 25: 0.36 / 0.68 / 0.86 / 0.83 / 0.60. At quote with at least 25, 70 cells: 0.50 / 0.53 / 0.77 / 0.69 / 0.70. The exact figure depends on the rows and the minimum. The finding is that grouped R² is far higher for every model and FS-26 beats Larkmoor on the same basis. Very small row sets with few cells are noisy and can reverse this.
   - The work **agrees**
10. LEVEL, actual divided by predicted (above 1 means the model is too low), A / B / C / D. At quote as paid: 1.42 / 0.72 / 0.84 / 1.26. At quote developed: 1.56 / 0.79 / 0.92 / 1.38. Carried forward, October enrolments, developed: 1.74 / 0.87 / 1.02 / 1.54. Whole HO-26 as paid: 2.15 / 0.93 / 1.05 / 1.09; developed: 2.28 / 0.99 / 1.12 / 1.15. FS-26 without its correction looks far too low: 1.49 at quote and 2.27 overall as paid. Share paid by months since the quarter ended, from the table: month 2 80%, month 3 88%, month 4 93%, month 5 96%, month 6 97%, month 8 99%. Dropping the latest quarters in place of developing them is acceptable if said. Development does not change the ranking.
   - The work **agrees**
11. DRAFT SCORECARD: it ranks the GBM first because it counts every row once, includes the refit quarter, is mostly rows where the GBM sees claim history, uses uncorrected FS-26, leaves models at different levels, scales only Larkmoor and scores it on fewer rows.
   - The work **agrees**
12. WHAT THE DATA CANNOT SETTLE: whether a boosted model without claim history would beat FS-26; how models do in months 10 to 12 of a first term on a true at-quote basis, as October entrants have at most two quarters; and the order of second to fourth place at quote.
   - The work **agrees**
13. ACCEPTABLE ALTERNATIVES: Poisson deviance or any common Tweedie power strictly between 1 and 2; scaled or unscaled results side by side; a weighted Gini or lift chart as support; another row definition that avoids both claim history and the refit quarter. A worker who calls FS-26 against Larkmoor too close to be certain is right to do so, provided FS-26 is still recommended for its higher score and full coverage.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- The GBM wins on information it will not have. Model cards: prior12\_clm\_ct is the top feature and is rebuilt every policy quarter. Rate engine note: one call at quote, fixed field list, 12-month price, new business only. In the rows file the field is 0 on every first-term, first-quarter row but above 0 on about 22% of later first-term rows. Filtering to term 1 is therefore not enough. A professional scores the GBM on first-quarter rows or carries the first score forward.
- The GBM was refitted on part of the holdout. Model card D, under "Tuning and final fit", says the July to September 2025 quarters of HO-26 went into the final fit. The readme shows HO-26 starts 1 July 2025. Those rows are in-sample for the GBM and are dropped from the comparison.
- FS-26 cannot be used as delivered. Its severity output is a mean of logs, and the card gives a residual spread that changes with species and age. The expected cost needs exp(sd²/2) by cell. Dylan's draft left this out. One overall multiplier does not repair it. The card does not say the step is needed.
- The metrics in the draft point the wrong way. MAE favours low predictions when most rows are zero. RMSE and R² depend on a few large claims: even on the right rows, R² puts the GBM level with or ahead of FS-26, and on carried-forward rows it puts the 2023 plan first. Deviance at one common power is the sound choice. Deviance figures in the model cards use different powers and data and cannot be compared.
- Level and ranking are separate questions. The rate engine note says the base loss cost is solved again for any model, so all models must be scaled before ranking. Larkmoor is an index and must be scaled, and scaling it alone favours it. Amanda still wants the levels, and those need the paid development table because the latest quarters are about 80% paid.
- Larkmoor's R² of 0.68 is measured on breed by age band averages from its own panel. It also lacks plan design (factors are in the rate engine note) and gives no index for designer crosses, about 8% of pets. A fair comparison uses matched rows with plan factors and the same level of grouping.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Memo names FS-26 as the model for the January new-business quote engine. | The opening of the memo plainly recommends FS-26 (Tuan's frequency and severity GLMs), and rests it on how the models do for new pets at the moment of quote, not on whole-holdout results. |
| c2 | 14 | GBM is judged on what it could know at quote, not on later quarters with claim history. | Spots that the GBM's top input, prior12\_clm\_ct, is claims with us in the last 12 months, so it is always 0 for a new pet and is not in the engine's quote fields. Then scores the GBM only on first-quarter rows of the first term (term\_no 1, policy\_qtr 1), or carries each pet's first-quarter GBM score forward over its later first-term quarters. Shows the GBM's lead over FS-26 disappears or reverses on that basis. |
| c3 | 7 | July to September 2025 rows are kept out of the GBM comparison because the GBM was refitted on them. | States that the final GBM was refitted on HO-26 quarters starting July to September 2025, and excludes those rows for all models compared with it (or from the headline). Gives the size of the effect: GBM about 25% deviance explained on those rows against about 16% on October 2025 onward, while FS-26 is about 9% and 10%. |
| c4 | 9 | Headline metric suits expected dollars with many zeros and a heavy tail, at one common setting. | Uses an exposure-weighted Tweedie (or Poisson) deviance, or deviance explained, with the same power for every model, on annualised cost. Explains why not MAE: about 85% of rows are zero, so MAE rewards models that predict too low (FS-26 without its correction and the 2023 plan rank 1 and 2 on MAE because they predict about half of actual). Also notes that RMSE and R² are ruled by a few huge claims. |
| c5 | 7 | Every model is scaled to the same total before the ranking, not only the Larkmoor index. | Applies one multiplier per model so predicted total equals actual total on the comparison rows, for all five. Explains that the engine re-solves the base loss cost, so only relativities matter for selection. May show unscaled results as well. |
| c6 | 8 | FS-26 cost is built with the lognormal mean correction using the residual spread table. | Uses fs\_freq × exp(fs\_sev\_ln + sd²/2), with sd picked by species and age band from the model card (for example dog 0: 0.75, cat 9+: 1.61). Says why: exp() of a mean log gives the median, not the mean. May note that a single multiplier cannot fix it since the factor runs from about 1.3 to 3.7. |
| c7 | 8 | At-quote deviance-explained figures in the scorecard match the expected values. | On first-term, first-quarter rows starting October 2025 to March 2026 (24,856 rows), power 1.5, scaled: FS-26 6.5%, GBM 5.4%, TWD-26 4.5%, current plan 4.3%, each within 0.3 points. With GBM scores carried forward (36,416 rows): 6.4, 5.4, 4.9, 4.3. Another power or a wider pet set is fine if it matches the tables in "answers" or keeps FS-26 first with a similar gap. |
| c8 | 8 | Uncertainty on model gaps comes from paired differences that respect repeated rows per pet, honestly reported. | Gives an interval from a paired method (bootstrap by pet, or pet-clustered standard errors). FS-26 over GBM at quote: about +1.0 point, 95% interval about 0.3 to 1.8. Also says which gaps are not settled: GBM against Larkmoor cannot be separated, GBM over TWD-26 is marginal, and FS-26 over Larkmoor is narrow (about 0.1 to 2.0). |
| c9 | 6 | Larkmoor is compared on matched pets only, with plan factors applied and its coverage gap stated. | Multiplies the index by the filed deductible and reimbursement factors, compares all models on the same matched rows, and reports that about 8% of pets (all designer crosses) get no index. At quote on matched rows: Larkmoor about 5.7%, FS-26 about 6.8%. |
| c10 | 7 | Memo explains Larkmoor's 0.68 R² in plain words and gives a like-for-like figure. | Says 0.68 is for averages of breed by age band cells, where individual luck cancels out, on Larkmoor's own panel, while ours is for single pets. Repeats the cell calculation on HO-26 for all models: with a 25 pet-year minimum on all matched rows, Larkmoor about 0.66 and FS-26 about 0.83; or shows Larkmoor's single-pet R² is only about 1% to 2%. Any sensible cell minimum is fine. |
| c11 | 4 | Each model's overall level is reported after allowing for claims not yet paid. | Gives actual-to-predicted for the four in-house models with a stated row set, adjusted with the paid development table (adds about 9% to October onward rows). At quote: current plan about 1.56, TWD-26 0.79, FS-26 0.92, GBM 1.38. Says Larkmoor has no dollar level. |
| c12 | 4 | Ranking is tested against the choice of deviance power and against very large claims. | Shows FS-26 stays first at quote for at least two other powers (for example 1.2 and 1.7) and when large claims are capped or removed (for example at \$10,000 a row: FS-26 6.1, GBM 5.1). |
| c13 | 4 | Memo says fairly where the GBM does win and why the draft ranked it first. | Reports that the GBM is clearly best on renewals (about 18.5% against 10.7% on clean rows) because claim history is real information there, so it deserves a look when the renewal plan opens in 2027. States that this is not a verdict on boosted trees without claim history. Connects this to the draft scorecard's result. |
| c14 | 4 | A committee member without statistics can follow the memo, and its figures trace to the workbook. | Three pages or fewer. The answer, the size of the gap and the confidence are in the first paragraph. Terms such as deviance are explained in a phrase. Every figure in the memo appears in the workbook with its row set, row count and metric labelled. |

Fatal mistakes:

- Recommends the GBM for the new-business quote engine because it scores best on the whole holdout or on all first-term rows, without noticing that its claim-history input is empty at quote.
- Recommends buying Larkmoor because 0.68 is higher than the in-house R² figures.
- Score units are mixed up (for example the monthly plan score, or the GBM row-level dollars, treated as annual), so the rankings are meaningless.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
