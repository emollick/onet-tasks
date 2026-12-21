# Select fields for a propane customer-loss score

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Data Scientists](../README.md) › everyday assignment for O\*NET task 21824

> **O\*NET task:** Apply feature selection algorithms to models predicting outcomes of interest, such as sales, attrition, and healthcare use.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Choose the few account fields that best predict which propane customers will leave, set their scoring points, and explain why each of 65 candidates was kept or dropped. |
|:---|:---|
| Employer (invented) | Larrabee Fuel Analytics, Bellingham, WA |
| To hand over | Excel workbook (three sheets) and a rerunnable Python or R script |
| Time a person needs from scratch | **18 hours** (three estimates: 16, 18, 20) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 27 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Selam Park, Controller, Tenmile Creek Propane  
> **To:** Caleb Zhou, Larrabee Fuel Analytics (caleb.zhou@larrabeefuel.com)  
> **Cc:** Yuki Mendoza  
> **Date:** Tuesday, September 15, 2026  
> **Subject:** Choosing the fields for our customer-loss score
>
> Caleb,
>
> Please choose the fields for our score of which residential customers will leave in the coming season. The export has 65 candidates. Our scoring table holds 12.
>
> The rules:
>
> 1. Twelve fields at most, and fewer if fewer do the job. A category counts as one field.
> 2. Every field must be known on July 1, when we score. The dictionary shows when each is filled in and which one we may not use.
> 3. No more than two outside fields. Yuki loads those by hand.
> 4. The table only multiplies and adds, so use logistic regression on the fields as they stand. It can hold separate points for each code and for a blank.
> 5. Choose and fit on 2024-25 only. Use 2025-26 once, at the end, as the check. The short model's AUC there must be within 0.01 of a logistic model using every permitted field.
>
> Our last vendor's list changed when we dropped one route. I want to see how often each field is picked when the selection is repeated on resampled accounts.
>
> Send me two things by Friday, September 25:
>
> - **An Excel workbook with three sheets.** First, the chosen fields in order of importance, with the points for each in the field's own units, and the constant. Second, all 65 candidates, each marked kept or dropped, with how often it was picked and the specific reason. If a field was dropped because it repeats another, name the other. Third, the 2025-26 check, short model against full.
> - **The script that produces it,** in Python or R. Yuki will rerun it and expects the same numbers.
>
> Yuki enters the points on Monday, October 5. I will read every line of the second sheet, so "not significant" is not a reason.
>
> Attached: accounts_2024-25.csv, accounts_2025-26.csv, field_dictionary.xlsx
>
> Selam Park  
> Controller, Tenmile Creek Propane, Lynden

Files that came with it ([all of them as text](inputs-as-text.md)):

- [accounts\_2024-25.csv](inputs/accounts_2024-25.csv) · CSV table, 882 KB
- [accounts\_2025-26.csv](inputs/accounts_2025-26.csv) · CSV table, 854 KB
- [field\_dictionary.xlsx](inputs/field_dictionary.xlsx) · Excel workbook, 57 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [choose\_fields.py](output/choose_fields.py) · Python code, 55 KB
- [tenmile\_loss\_score\_fields.xlsx](output/tenmile_loss_score_fields.xlsx) · Excel workbook, 22 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Selam,
>
> I've built the workbook and the script. Ten fields do the job, and they pass your 2025-26 check. The short model's AUC is 0.798. The model using all 59 permitted fields scores 0.790, or 0.792 in a version tuned to handle a long list.
>
> **The ten, in order of importance:**
> 1. `listed_for_sale` (outside)
> 2. `tank_owner`
> 3. `gas_main_on_street` (outside)
> 4. `gal_chg_pct`
> 5. `delivery_type`
> 6. `price_calls_12m`
> 7. `price_vs_area`
> 8. `complaints_12m`
> 9. `tenure_yrs`
> 10. `autopay`
>
> **Stability:** I repeated the selection on 1,000 resamples of the accounts. Nine of the ten were picked in at least 98% of them. The tenth, `tenure_yrs`, shares its picks with `cust_since`, which is the same fact written as a year. One or the other was picked in 98%. No other dropped field passed 19%. Leaving out each of the eight routes in turn gave the same ten every time, counting those two as one.
>
> **Three choices of mine to check:**
> - **`tenure_yrs` instead of `cust_since`:** The selection slightly preferred `cust_since` (59% against 40%). I kept `tenure_yrs` because it moves on by itself each year, and the AUC is practically the same.
> - **`price_vs_area` is not counted as an outside field:** The dictionary lists it as back office, and it loads itself. If you do count it, `last_price_gal` can take its place for about 0.005 of AUC, but the points would need refitting.
> - **Ten fields, not seven:** On 2024-25 alone, the top seven would already come within 0.01 of the full model. I kept the last three because each still improves the score.
>
> **Two things to know:**
> - `heat_pump_permit_24m` was dropped only because of your two-outside limit. It is the first field to add if you ever allow a third.
> - `gal_chg_pct` is not weather-adjusted. That did no harm in 2025-26, but check it after an unusually warm or cold year.
>
> After seeing the 2025-26 result I changed only wording, layout and how the importance order is measured. The fields and points did not change.
>
> **For Yuki:** The first sheet ends with three real accounts and their correct scores, to test the table after entry. Put the script in the same folder as the three attachments and run it; it takes about three minutes. My reruns gave an identical workbook each time.
>
> Files are in output/:
> - tenmile_loss_score_fields.xlsx
> - choose_fields.py
>
> Caleb

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I reran the script and every cell matched. The points give the stated accuracy on the 2025-26 accounts, all five rules are met, and each field has a specific reason. The "slightly more often" wording changes no decision.
- **Nothing** (counts). Rerunning the script gave an identical workbook, and a separate calculation matched the points and the 2025-26 result. It keeps to all the rules and gives a specific reason for every field. "Slightly more often" changes nothing.
- **Nothing**. It follows every rule, gives a specific reason for all 65 fields, and passes the 2025-26 check. I reran the script and got identical numbers. The loose "slightly more often" wording sits beside the correct figures and changes nothing.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The second sheet says the year the account opened was picked "slightly more often" than years as a customer. The gap is clear, 58.6% against 40.3%. Both figures are shown and the two fields work equally well, so the choice stands. *(wording)*

The verdict: The ten fields follow every rule, the points are sound, and the short list beats the full model on the 2025-26 check. Rerunning the script gives identical numbers, and each dropped field has a specific reason. The only flaw is one understated phrase.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | Every one of the 65 fields gets a specific, evidence-backed reason with counts, and the script reproduces the workbook exactly. | Every one of the 65 fields gets a specific, number-backed reason, with its pick rate and the field it repeats named. | Every one of the 65 candidates gets its own specific, evidence-based reason, and repeated fields are named and handled honestly. |
| What holds it back | The second and third sheets are dense, and seven fields would already have met the accuracy rule, though it says so openly. | The second sheet is dense, and ten fields are kept although the workbook itself shows seven would meet the 0.01 limit. | The second and third sheets are dense with small technical notes, and seven fields might have done the job as well as ten. |
| Why this grade | It follows every rule, avoids the fields that leak the answer, and passes the 2025-26 check. Rerunning the script gave identical numbers. Test accounts for checking data entry go beyond what most professionals would supply. | It follows every rule, passes the final check, and rerunning the script gave identical numbers. It also adds test accounts for checking data entry and plain reasons for each field, which most professionals would not supply. | It follows every rule, avoids the fields that give away the answer, and passes the next-year check. The script reran to the same headline results. Reasons are concrete, and test accounts help Yuki enter points correctly. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Rerunning the script gave an identical workbook, and the points pass the 2025-26 check. Every rule is met and all 65 fields have specific reasons. Two slightly mismatched counts change no decision or points.
- **Nothing** (counts). It follows every rule, passes the 2025-26 check and gives specific reasons for all 65 fields. Rerunning the script gave an identical workbook. The two small miscounts in the reasons change no decision or points.
- **Nothing**. The list follows every rule and passes the 2025-26 check, and rerunning the script gave an identical workbook. Two explanations are off by a rounding hair, which changes no decision and none of the points Yuki enters.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. Two reasons on the second sheet round the cut-off but count from the unrounded one. "120 days or more: 120 of 910 left" should be 121 of 923, and "13 years or more: 9.4%" should be 9.3%. No decision or points change. *(wording)*

The verdict: The ten fields follow every rule, the points are right, and the short model passes the 2025-26 check. Rerunning the script reproduces every number, and each of the 65 fields gets a specific reason. The only flaw is two slightly rounded cut-offs in the wording.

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
| What it does best | Every one of the 65 fields gets a specific, number-backed reason, and rerunning the script reproduces the workbook exactly. | Every one of the 65 fields gets a specific, checkable reason with counts, and repeated fields are named. | Every one of the 65 fields gets a specific, number-backed reason, and the points reproduce the claimed 2025-26 result when recalculated. |
| What holds it back | The second sheet is dense, and two reasons quote counts that do not quite match their rounded cut-offs. | The second sheet is dense, and two of its reasons use a rounded cut-off that does not match the count beside it. | The second sheet is dense, and two of its reasons carry tiny rounding mismatches between the stated cut-off and the count. |
| Why this grade | It follows all five rules, passes next year's check and gives points ready to enter, with test accounts. A rerun matched every cell. Judgment calls are disclosed, and the only slips are two trivial rounding mismatches. | It follows every rule, passes the next-year check, and the script reran to the same result. It also adds test accounts for data entry and openly flags its own choices. The only errors are two harmless rounding slips. | It follows every rule, passes the accuracy check, and reruns to the same results. It explains each dropped field concretely, flags its own judgment calls and adds test accounts for data entry. The only slips are trivial. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Reran choose\_fields.py on the three inputs: about 2 minutes, and every cell value matched the submitted workbook (0 differences).
- Refitted the ten-field logistic model independently in statsmodels: all points, the blank points and the constant match to 4 decimals.
- Recomputed the 2025-26 AUC with scikit-learn: 0.7980 for the short model, as stated. The full models at 0.7899 and 0.7924 were reproduced, so the 0.01 rule passes.
- Tried stronger shrinkage (30 to 1000) for the full model: it does worse both in cross-validation and on 2025-26, so the comparison model was not weakened.
- Checked whether fewer fields would do: the top seven score only 0.775 on 2025-26, which is outside 0.01 of the full model, so keeping ten is justified.
- Checked the rules: ten fields, two outside fields, credit\_band and the five during/after-season fields never entered, and 59 permitted fields correctly counted.
- price\_vs\_area is listed as back office in the dictionary and loads itself, so not counting it as outside is correct. The message discloses this.
- Checked the sheet 2 reasons against the data (route, ZIP, tank size, appliance, tank count, rent, fee formula, call totals, correlations, service plan, run-outs): the figures agree.
- Tested the past\_due\_91 claim by removing the two large accounts and resampling: its picks collapse, as stated.
- Compared the three test accounts with the CSV and traced their formulas: inputs and totals are correct.
- Checked blanks and codes in both files: only gal\_chg\_pct is blank among the kept fields, and R7A/R7B are handled for the full model only.
- Looked at the page images of all three sheets: all 65 candidates are present and readable, with no clipped or overlapping text that matters.
- Compared the message's figures (AUCs, pick rates, route runs, 0.005 swap cost, heat-pump note) with the workbook: consistent.

Inspector 2:

- Reran choose\_fields.py twice, once with --data and once in the same folder as the attachments. Each took about two minutes. The --data run's workbook matched the submitted one in every cell (0 differences), and the same-folder run gave the same three AUCs.
- Refitted the ten-field model independently in scikit-learn: 2025-26 AUC 0.798, as stated.
- Refitted a 59-field model independently with shrinkage: 2025-26 AUC 0.792, so the 0.01 test is passed.
- Checked field eligibility: 59 permitted fields, the five late fields and credit\_band excluded, and only two outside fields kept.
- Tested fewer fields on 2025-26: the top seven score 0.775, which fails the 0.01 test against 0.790 and 0.792. Keeping more than seven is justified.
- Checked blanks: only gal\_chg\_pct is blank among the ten fields, 589 accounts in 2024-25 and 615 in 2025-26, as stated.
- Repeated the resampling with a different seed (400 runs): pick rates are close to those reported.
- Removed the two large past\_due\_91 balances and resampled: its picks fell from 19% to 0.3%, so the stated reason holds.
- Compared the three test accounts with the CSV and traced their formulas: inputs, points and totals are right.
- Recalculated many of the sheet 2 counts, leave rates and correlations: they match the data, apart from two rounded cut-off labels.
- Viewed all five page images: nothing is cut off, overlapping or unreadable.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. 65 candidates fall to 59 permitted. Dropped by rule: gal\_season, acct\_status\_now, final\_bill\_date, tank\_pickup\_wo and winback\_mailed (dictionary: filled in during or after the season) and credit\_band (dictionary: bureau agreement bars scoring use).
   - The work **agrees**
2. The supported list is 10 fields: tank\_owner, delivery\_type, gal\_chg\_pct, price\_vs\_area, autopay, price\_calls\_12m, complaints\_12m, tenure\_yrs, gas\_main\_on\_street, listed\_for\_sale. Forward selection on 2024-25 with 5-fold cross-validation reaches AUC about 0.791 at 10 fields and only 0.793 at 12, so fields 11 and 12 add almost nothing. cust\_since is an equal stand-in for tenure\_yrs (correlation 1.00), but only one of them belongs. A list of 11 or 12 that contains these ten is allowed but weaker against 'fewer if fewer do the job'.
   - The work **agrees**
3. Outside fields: the best pair is listed\_for\_sale and gas\_main\_on\_street (cross-validated AUC about 0.793 alongside the same other fields, against 0.780 and 0.774 for the pairs using heat\_pump\_permit\_24m). heat\_pump\_permit\_24m carries real signal (picked in about 84% of half-samples) and is dropped because of the two-field limit, not for lack of signal.
   - The work **agrees**
4. Pick rates: over 100 half-samples with an L1 logistic model, the first nine of the ten fields are picked 96 to 100% of the time. tenure\_yrs and cust\_since split the vote at about 54% each because they are the same measure. gal\_prior\_12m and gal\_24m also look high (about 92%) only because their blanks fall on the same under-two-years accounts as gal\_chg\_pct. Exact rates depend on method and penalty.
   - The work **differs, and the work is right**: Stepwise selection on 1,000 resamples gives gal\_prior\_12m 2% and tenure\_yrs/cust\_since 40/59; a valid method, and it reproduces.
5. Points (unpenalised logistic fit on 2024-25, 3,640 accounts, 463 left, raw units): constant -3.24; tank\_owner CU +0.98; delivery\_type WC +0.82; gal\_chg\_pct -0.0175 per percentage point, blank +0.73 (blank scored as zero plus its own points); price\_vs\_area +1.51 per dollar; autopay Y -0.64; price\_calls\_12m +0.62 each; complaints\_12m +0.55 each; tenure\_yrs -0.038 per year; gas\_main\_on\_street Y +1.10; listed\_for\_sale Y +1.90. Light penalties or another way of coding blanks move these slightly; signs should match.
   - The work **agrees**
6. Check on 2025-26 (3,534 accounts, 387 left): the ten-field model has AUC about 0.798; the logistic model on all 59 permitted fields has about 0.791 (0.790 to 0.799 depending on penalty). The short model is within the 0.01 limit and roughly level with or ahead of the full one. Mean predicted rate is 10.8% against 11.0% actual.
   - The work **agrees**
7. Repeats to be named on the second sheet: cust\_since = tenure\_yrs; gal\_per\_hdd = gal\_12m divided by a constant; gal\_24m = gal\_12m + gal\_prior\_12m; revenue\_12m follows gal\_12m (r 0.98); last\_price\_gal (r about 0.9 with price\_vs\_area), avg\_price\_12m and margin\_gal repeat price\_vs\_area; tank\_rent\_12m largely repeats tank\_owner; calls\_12m contains price\_calls\_12m and complaints\_12m; fees\_12m follows runouts\_12m (r about 0.87).
   - The work **agrees**
8. route\_code cannot be relied on: R8 was folded into R2 and R7 split into R7A and R7B in June 2025, so codes R7A and R7B in the 2025-26 file have no points from 2024-25. The full model must handle these unseen codes without failing.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
