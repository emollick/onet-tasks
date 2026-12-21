# Build the library's covariance estimation module

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Financial Quantitative Analysts](../README.md) › everyday assignment for O\*NET task 15990

> **O\*NET task:** Develop core analytical capabilities or model libraries, using advanced statistical, quantitative, or econometric techniques.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write and test a Python module estimating volatilities, correlations and covariances for commodity futures and currencies, then produce its baseline results workbook. |
|:---|:---|
| Employer (invented) | Norquist-Lowry Grain Company, Minneapolis, MN |
| To hand over | Python module, test file, updated package file and Excel baseline workbook |
| Time a person needs from scratch | **14 hours** (three estimates: 14, 14, 16) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 8 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#quant-library** | Norquist-Lowry Grain Company, Minneapolis  
> Monday, June 15, 2026
>
> **Elizabeth Robinson** 8:42 AM  
> Good morning, Jin. The covariance specification (QL-2026-14, version 1.1) was approved last week, and I would like you to build the module for the nlq library. Alejandra's document is attached, together with the current library code, the contributing guide, and the data for the baseline run.
>
> **Elizabeth Robinson** 8:44 AM  
> Please hand over the following by Thursday at noon, as the office is closed on Friday:
>
> 1. `nlq/covariance.py`, complete, with the public interface in section 4 of the specification
> 2. `tests/test_covariance.py`
> 3. `nlq/__init__.py`, updated for release 1.8.0
> 4. `cov_baseline_20260612.xlsx`, the baseline run described in section 6
>
> **Vincent Willis** 8:51 AM  
> Good morning. I will merge the files as you send them, so please follow CONTRIBUTING.md. The point that matters most to me is the restriction to numpy and pandas, because this will run on the overnight batch servers. `returns.py` and its tests are a fair guide to house style. Please leave `_common.py` and `returns.py` as they are.
>
> **Priya Barnes** 9:03 AM  
> Thank you, Jin. Market Risk will load the baseline workbook on Thursday afternoon and compare it with our own figures. Please make sure that its numbers come from the module itself, and that the matrices are stored as values with tickers along both edges. We will also call `build_covariance` directly, so clear docstrings would be appreciated.
>
> **Elizabeth Robinson** 9:06 AM  
> Thank you both. Jin, the files are in the project folder, laid out as they sit in the repository.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CONTRIBUTING.md](inputs/CONTRIBUTING.md) · text, 2 KB
- [QL-2026-14\_covariance\_spec.docx](inputs/QL-2026-14_covariance_spec.docx) · Word document, 42 KB
- [data/returns\_panel\_20260612.csv](inputs/data/returns_panel_20260612.csv) · CSV table, 145 KB
- [data/universe.csv](inputs/data/universe.csv) · CSV table, 2 KB
- [nlq/\_\_init\_\_.py](inputs/nlq/__init__.py) · Python code, 1 KB
- [nlq/\_common.py](inputs/nlq/_common.py) · Python code, 2 KB
- [nlq/returns.py](inputs/nlq/returns.py) · Python code, 3 KB
- [tests/test\_returns.py](inputs/tests/test_returns.py) · Python code, 2 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [cov\_baseline\_20260612.xlsx](output/cov_baseline_20260612.xlsx) · Excel workbook, 29 KB
- [nlq/\_\_init\_\_.py](output/nlq/__init__.py) · Python code, 1 KB
- [nlq/covariance.py](output/nlq/covariance.py) · Python code, 21 KB
- [tests/test\_covariance.py](output/tests/test_covariance.py) · Python code, 18 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> The covariance module, its tests, the 1.8.0 `__init__.py` and the baseline workbook are ready. All 69 tests pass, including the existing `returns.py` ones. I also recomputed every workbook figure by a separate route; the two agree to within 1e-9.
>
> **Baseline as of 12 June 2026** (20 tickers, 504 rows from 3 July 2024)
>
> | | EWMA | Shrinkage |
> |---|---|---|
> | Reference book, one-day volatility | \$424,746 | \$439,309 |
> | Smallest eigenvalue, before → after repair | -0.0035 → 0.0001 | 0.0749, no repair needed |
> | Shrinkage intensity (lambda) | n/a | 0.073 |
> | Complete rows | 291 (not used by this method) | 291 |
>
> **Elizabeth and Alejandra: two points on the inputs.** I followed the specification and data as given; neither point holds up the merge.
>
> 1. **RSU duplicates RS and USDCAD.** It is RS less USDCAD by construction, so the matrix is close to singular.
>    - **EWMA:** RSU is the reason the matrix needs repair. Without it, the smallest eigenvalue is 0.036. With it, the repaired matrix has a condition number of about 41,000, so treat hedge ratios from its inverse with care.
>    - **Shrinkage:** RSU's short history cuts the sample from 446 complete rows to 291. Shrinking also breaks the link between the three series. RS less USDCAD less RSU shows 0.55% daily volatility, against about 0.06% measured directly.
>    - **Suggestion:** for hedge ratios, leave RSU out and carry its exposure on RS and USDCAD. On that basis the book comes to \$423,842 (EWMA) and \$440,713 (shrinkage).
>
> 2. **The wheat returns around 3 July 2025 look wrong.** ZW, KE and MWE rose 14%, 14% and 11% that day, then fell 10%, 10% and 8% on 7 July. Please have someone check those settlements. Leaving out both days changes the book by -0.6% (EWMA) and -1.1% (shrinkage).
>
> **Vincent:**
> - The module imports only the standard library, numpy and pandas. `_common.py` and `returns.py` are unchanged.
> - I made three choices where the specification is silent:
>   - A matrix within 1e-8 of the eigenvalue floor counts as meeting it.
>   - Lambda is 1 when every sample correlation is zero.
>   - `nearest_correlation` also rejects a matrix whose row and column tickers differ.
>
> **Priya:**
> - The workbook holds values only, at full precision, with tickers along both edges.
> - To reproduce it, call `build_covariance(panel[tickers], method=..., asof="2026-06-12")`, with the tickers marked Y in `universe.csv`, in file order. Drop BFSTL before the call, because its short history raises an error.
> - Volatilities are the same under both methods, as specified, so there is one Vol sheet.
>
> Files are in `output/`:
> - nlq/covariance.py
> - nlq/__init__.py
> - tests/test_covariance.py
> - cov_baseline_20260612.xlsx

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

- **Nothing**. The code follows the approved specification, its tests pass, and rerunning it reproduces the workbook exactly. The one known fault is a slightly misnamed setting in an error message for a value nobody would sensibly use.
- **Nothing** (counts). The code follows the specification, its 69 tests pass, and rerunning it reproduces the workbook's figures exactly. The one known fault is a slightly misnamed setting in an error message for an unrealistic input, which still stops correctly.
- **Nothing**. The code follows the approved specification, all its tests pass, and rerunning it reproduces the workbook's figures exactly. The one fault is a slightly misnamed setting in an error message for a value nobody would sensibly choose.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. Calling build\_covariance with the shrinkage method and min\_corr\_obs=1 gives an error about "min\_obs", a setting that function does not have. It should name min\_corr\_obs, and the help text should say the minimum is 2 for shrinkage. *(wording)*

The verdict: The module follows the specification, its tests pass, and every workbook matrix and volatility matches a fresh run of the code, so Market Risk can rely on it. The only fault is one error message that names the wrong setting in a rare case.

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
| What it does best | The module follows the specification's formulas and error rules exactly, and every matrix in the baseline workbook reproduces from it to the last digit. | The module follows the specification exactly, and every matrix in the baseline workbook reproduces to the last digit when the code is rerun. | The module follows the specification's formulas exactly, and every matrix in the baseline workbook reproduces from it with zero difference. |
| What holds it back | One error message under the shrinkage method names the wrong setting, and no note tells Market Risk why the EWMA matrix needed repair. | One error message names a setting the caller never passed, and no short note tells Market Risk that the day-to-day matrix needed repair. | One error message names a setting the caller never used, and nothing tells Market Risk why the day-to-day matrix needed repair. |
| Why this grade | All four files are ready to merge. The 69 tests pass in under a second and check results by independent routes. The workbook matches the code exactly, and the only fault found is one misnamed setting. | All four files are ready to merge. The calculations match the approved specification, the 69 tests pass in under a second using hand-worked answers, and the workbook matches the code exactly. The only confirmed flaw is one misleading error message. | All four files are ready to merge and use. The 69 tests pass, the workbook matches the code exactly, and house rules are followed. The only confirmed fault is a slightly misleading error message in a rare case. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All four files follow the specification, the tests pass, and rerunning the module reproduces every matrix and headline figure. The one known fault is a slightly misnamed setting in an error message for a setting nobody would realistically use.
- **Nothing** (counts). The code follows the approved specification, all 69 tests pass, and re-running it reproduced the workbook exactly. Suspect wheat prices are flagged. The one confirmed fault is a misnamed setting in a rarely seen error message.
- **Nothing**. The code follows the approved specification, all tests pass, and rerunning it reproduces the workbook exactly. The one known fault is a slightly misnamed setting in an error message for an input nobody would sensibly use.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. If the main function is run with the shrinkage method and a minimum of 1 complete row, the error blames "min\_obs", a setting that function does not have. It should name "min\_corr\_obs" and the documentation should state the minimum of 2. *(wording)*

The verdict: The module follows the specification, all 69 tests pass, and the workbook matches the module's output exactly. The cover note also flags real data problems. The only fault is one error message that names the wrong setting, in a case normal use would not reach.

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
| What it does best | The module follows the specification's formulas exactly, and the workbook's matrices and book volatilities match what the code produces when rerun. | The module follows the specification exactly, and the baseline workbook reproduces from it to the last digit, backed by hand-worked and independently computed tests. | It implements the specification exactly, and the workbook reproduces from the module to the last digit, with the suspect input data flagged and quantified. |
| What holds it back | One error message names a setting the caller never sees, when shrinkage is run with a minimum of one complete row. | One error message under the shrinkage method names a setting the main function does not have, and the minimum of two is undocumented there. | One rare error message names a setting the caller never used, and the minimum of 2 is undocumented in the main function. |
| Why this grade | All four files are ready to merge and load. The numbers reproduce, all 69 tests pass, and the message flags a redundant canola series and suspect wheat prices that many would miss. The only slip is trivial. | All four files can be used as delivered: the code matches the approved method, the tests pass and the workbook figures reproduce. It also warns of a redundant canola series and suspect wheat prices. The only slip is trivial. | Everything requested is delivered and correct: I re-ran the code, tests and headline figures and all matched. It also spots a redundant series and suspicious wheat prices that many professionals would miss. The only flaw is trivial. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Ran the full test suite in a rebuilt repository: 69 passed in under 1 s, including the existing returns.py tests, as the message claims.
- Recomputed EWMA volatility, EWMA correlation, shrinkage and lambda with my own code from the spec formulas: they match the workbook to rounding.
- Recomputed the nearest-correlation repair with my own Dykstra code run to 1e-14: the matrix agrees to 3.5e-10, the floor is met within 1e-8, and the Frobenius shift is 0.00497.
- Compared the workbook matrices with build\_covariance output: identical to the last digit. They are stored as values, with 20 tickers in universe.csv order on both edges and BFSTL left out.
- Recomputed reference book volatility: \$424,746 EWMA and \$439,309 shrinkage, both as stated.
- Checked the Summary and Vol sheets: every scalar field and setting is present, descriptions and groups match universe.csv, and annualisation uses sqrt(252).
- Checked the message's RSU claims: smallest eigenvalue 0.036 without RSU, condition number about 40,760, 446 against 291 complete rows, 0.55% against about 0.06% spread volatility, and \$423,842 / \$440,713 without RSU. All hold.
- Checked the wheat claims for 3 and 7 July 2025: log returns are +14.4/+14.3/+11.0% and then -10.4/-10.0/-7.8%. Blanking wheat on both days moves the book -0.56% and -1.07%, consistent with the message.
- Ran build\_covariance over rolling as-of dates with three half-lives and three eigenvalue floors: no convergence failures and the floor was always met.
- Tried the error paths (short series, zero variance, BFSTL included, out-of-range settings): the right exception types are raised. One message names the wrong argument.
- Checked \_\_init\_\_.py: version is 1.8.0 and all new public names are exported. The module imports only the standard library, numpy and pandas.
- Checked signatures and defaults against spec section 4: they match, and settings are keyword-only.
- Looked at page images for the Summary, Vol, Corr\_EWMA and one covariance sheet: no overlaps or missing parts.

Inspector 2:

- Ran the full suite in a clean repo layout: 69 passed in under 2 seconds. The library imports only the standard library, numpy and pandas.
- Rebuilt EWMA volatility, EWMA correlation, shrinkage correlation with lambda, and the Dykstra repair in separate code. All 20x20 matrices and volatilities in the workbook match to within 4e-10.
- Compared the workbook with the module's own output: the matrices are identical, stored as values, with tickers in universe.csv order on both edges.
- Recomputed the Summary figures: book volatility 424,746 and 439,309, lambda 0.0730, 291 complete rows, smallest eigenvalue -0.003538 repaired to 0.0001, Frobenius shift 0.00497. All agree.
- Checked the RSU claims in the message: smallest eigenvalue 0.036 without RSU, condition number about 41,000, 446 against 291 complete rows, 0.55% against about 0.06% spread volatility, and book 423,842 and 440,713. All reproduced.
- Checked the wheat claim: the 3 and 7 July 2025 moves are in the panel as described. Masking the wheat returns on those days gives -0.56% (EWMA) and -1.07% (shrinkage), in line with the stated -0.6% and -1.1%.
- Ran build\_covariance for every as-of date from row 400 to the end of the panel, with and without RSU, under both methods. There were no convergence failures, and the only errors were correct insufficient-data errors.
- Ran nearest\_correlation on random indefinite matrices of size 5 to 80: it converged in at most 92 iterations.
- Tried the error paths in section 5 of the specification: short series, disjoint pairs, zero variance, early as-of date, bad settings, non-square, asymmetric or missing-value input, and duplicate tickers. The exception types and messages are right.
- Broke the code in nine ways to test the tests. Eight were caught; only a changed default lookback was not.
- Checked the signatures, defaults, result fields, \_\_init\_\_.py exports and version 1.8.0 against section 4 of the specification and CONTRIBUTING.md. They match.
- Looked at page images 1, 2, 3 and 5 of the workbook: they are readable, with nothing cut off, and all six sheets are present.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Baseline window: 504 rows from 2024-07-03 to 2026-06-12, 20 tickers (BFSTL excluded), 291 complete rows. Complete rows are limited by RSU, which starts 2025-03-03 and has 322 observations in the window.
   - The work **agrees**
2. EWMA volatility, half-life 42, annualised by sqrt(252): ZC 17.005%, ZS 17.576%, ZW 30.524%, MWE 25.173%, RS 21.768%, NG 79.989%, USDCAD 4.958%. Zero mean, ages counted on all panel rows, weights renormalised over available days.
   - The work **agrees**
3. Raw pairwise EWMA correlation (half-life 126) is not positive semidefinite: min\_eig\_raw = -0.003538, caused by unequal history and holidays in RS, RSU and USDCAD. psd\_adjusted is True.
   - The work **agrees**
4. After Higham projection with Dykstra correction and floor 1e-4: min\_eig\_final = 0.0001000, frobenius\_shift = 0.004971. RS/RSU correlation goes from 0.96988 to 0.96661; ZC/ZS stays at 0.46285.
   - The work **agrees**
5. Shrinkage intensity lambda = 0.07299 (Schafer-Strimmer, n = 291). Smallest eigenvalue 0.07490, so no repair: psd\_adjusted False, frobenius\_shift 0. ZC/ZS correlation 0.45299, RS/RSU 0.89056.
   - The work **agrees**
6. Reference book one-day dollar volatility, sqrt(x' cov x): about USD 424,746 under EWMA and USD 439,309 under shrinkage.
   - The work **agrees**
7. One-day covariance ZC/ZS: 5.4897e-05 under EWMA, 5.3727e-05 under shrinkage. ZC variance 1.14750e-04 under both, as the volatilities are shared.
   - The work **agrees**
8. Published check for nearest\_correlation: Higham's 3x3 matrix [[1,1,0],[1,1,1],[0,1,1]] with a floor near zero gives off-diagonals 0.7607 and 0.1573 and Frobenius distance 0.5278. One-step eigenvalue clipping does not give this.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
