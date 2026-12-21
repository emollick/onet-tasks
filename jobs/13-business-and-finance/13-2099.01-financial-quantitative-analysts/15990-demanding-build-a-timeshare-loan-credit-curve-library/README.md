# Build a timeshare loan credit curve library

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Financial Quantitative Analysts](../README.md) › demanding assignment for O\*NET task 15990

> **O\*NET task:** Develop core analytical capabilities or model libraries, using advanced statistical, quantitative, or econometric techniques.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build a tested Python library that estimates loan default and prepayment, run a 2026 loan pool through it, and explain the results. |
|:---|:---|
| Employer (invented) | Calico Basin Acceptance Corp., Las Vegas, NV |
| To hand over | Python package with tests and README, Excel results workbook, and model note of up to four pages |
| Time a person needs from scratch | **75 hours** (three estimates: 72, 75, 76) |
| Left for a person after the AI | **1 hour 35 minutes**, so 97.9% of a person's time is saved (three judges: 1 hour 30 minutes, 1 hour 35 minutes, 1 hour 45 minutes) |
| Mistakes that matter | **3**, and 2 harmless slips |
| The AI worked for | 35 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **WORK ORDER WO-26-0817**  
> **Queue:** Quant and Analytics  
> **Opened:** Mon 10 Aug 2026, 1:42 PM  
> **Requester:** Maria Romero, SVP Capital Markets, Calico Basin Acceptance Corp.  
> **Priority:** High. Needed Fri 21 Aug  
> **Subject:** Build the credit curve library (QL-07) and run 2026-B through it
>
> Typing this between calls, sorry.
>
> We need QL-07 built. Capital Markets, Finance and Pricing each run their own default curve and no two agree. I want one library that estimates default and prepayment from our own loan tape and projects any set of notes. Soo-ah's requirements doc has the calls, the conventions and the tables. Please stick to it, other people are coding to those names.
>
> First use is the 2026-B pool. The base case goes to the rating agency on the 28th and gets tested against the triggers in the term summary, so the monthly timing matters to me as much as the lifetime number.
>
> Hand over:
>
> 1. `calico_curves`, a Python package with its tests and a short README on how to run it
> 2. `curves_2026Q3.xlsx`, the results workbook, tables T1 to T6
> 3. A model note, Word or PDF, four pages max
>
> Two things people will ask about:
>
> - Sharon Hill (CFO) has seen 20.15% lifetime default on 2026-B from the current tool. Whatever you get, she'll want to know why it moved or why it didn't. That's the bridge table.
> - Lantern Mesa. Lucas and Wayne disagree and the thread is attached. I need one answer in the base case, and the reasons in the note.
>
> Selam Wilson in Finance will use the same library on the whole book for the September reserve, so it can't only work for this pool.
>
> Attached: July tape and dictionary, the 2026-B pool file and term summary, the developer purchase agreement (the two articles that matter), Svetlana's cutover email, Legal's letter log, the Lantern Mesa thread, Ryan's current tool with its output, and QL-07.
>
> I'm in New York through Thursday and won't be picking up. If something's unclear, make the call and say so in the note.
>
> Maria

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2023-01-19\_servicing\_cutover.eml](inputs/2023-01-19_servicing_cutover.eml) · email, 1 KB
- [2026-08-06\_RE\_Lantern\_Mesa.eml](inputs/2026-08-06_RE_Lantern_Mesa.eml) · email, 3 KB
- [2026-B\_preliminary\_term\_summary.pdf](inputs/2026-B_preliminary_term_summary.pdf) · PDF, 5 KB
- [MLPSA\_conformed\_Art\_II\_V.pdf](inputs/MLPSA_conformed_Art_II_V.pdf) · PDF, 6 KB
- [QL-07\_requirements.docx](inputs/QL-07_requirements.docx) · Word document, 38 KB
- [curve\_tool\_v3.py](inputs/curve_tool_v3.py) · Python code, 2 KB
- [curves\_current\_tool.xlsx](inputs/curves_current_tool.xlsx) · Excel workbook, 14 KB
- [exit\_letter\_log.xlsx](inputs/exit_letter_log.xlsx) · Excel workbook, 54 KB
- [loan\_tape\_20260731.csv](inputs/loan_tape_20260731.csv) · CSV table, 2.1 MB
- [pool\_2026B\_cutoff.csv](inputs/pool_2026B_cutoff.csv) · CSV table, 140 KB
- [tape\_data\_dictionary.xlsx](inputs/tape_data_dictionary.xlsx) · Excel workbook, 9 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [calico\_curves/calico\_curves/\_\_init\_\_.py](output/calico_curves/calico_curves/__init__.py) · Python code, 1 KB
- [calico\_curves/calico\_curves/\_\_main\_\_.py](output/calico_curves/calico_curves/__main__.py) · Python code, 1 KB
- [calico\_curves/calico\_curves/backtest.py](output/calico_curves/calico_curves/backtest.py) · Python code, 3 KB
- [calico\_curves/calico\_curves/bridge.py](output/calico_curves/calico_curves/bridge.py) · Python code, 6 KB
- [calico\_curves/calico\_curves/evidence.py](output/calico_curves/calico_curves/evidence.py) · Python code, 5 KB
- [calico\_curves/calico\_curves/figures.py](output/calico_curves/calico_curves/figures.py) · Python code, 3 KB
- [calico\_curves/calico\_curves/hazards.py](output/calico_curves/calico_curves/hazards.py) · Python code, 4 KB
- [calico\_curves/calico\_curves/model.py](output/calico_curves/calico_curves/model.py) · Python code, 26 KB
- [calico\_curves/calico\_curves/simulate.py](output/calico_curves/calico_curves/simulate.py) · Python code, 6 KB
- [calico\_curves/calico\_curves/tape.py](output/calico_curves/calico_curves/tape.py) · Python code, 12 KB
- [calico\_curves/calico\_curves/workbook.py](output/calico_curves/calico_curves/workbook.py) · Python code, 26 KB
- [calico\_curves/config/run\_2026Q3.json](output/calico_curves/config/run_2026Q3.json) · JSON data, 3 KB
- [calico\_curves/pyproject.toml](output/calico_curves/pyproject.toml) · TOML file, 1 KB
- [calico\_curves/README.md](output/calico_curves/README.md) · text, 3 KB
- [calico\_curves/tests/conftest.py](output/calico_curves/tests/conftest.py) · Python code, 6 KB
- [calico\_curves/tests/test\_july\_2026.py](output/calico_curves/tests/test_july_2026.py) · Python code, 3 KB
- [calico\_curves/tests/test\_model.py](output/calico_curves/tests/test_model.py) · Python code, 10 KB
- [calico\_curves/tests/test\_tape.py](output/calico_curves/tests/test_tape.py) · Python code, 6 KB
- [curves\_2026Q3.xlsx](output/curves_2026Q3.xlsx) · Excel workbook, 50 KB
- [model\_note\_QL-07.docx](output/model_note_QL-07.docx) · Word document, 187 KB

model\_note\_QL-07.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="model_note_QL-07.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="model_note_QL-07.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Maria,
>
> I've built the QL-07 library, the results workbook (T1 to T6) and a four-page model note. The new base case for 2026-B is **17.80% lifetime gross default**, with a 90% interval of 16.44% to 19.20%. It is inside every trigger on the dates listed.
>
> | Cumulative default | Month 12 | Month 24 | Month 36 | Month 60 | Lifetime |
> |---|---|---|---|---|---|
> | New base case | 5.62% | 10.18% | 12.88% | 15.85% | 17.80% |
> | Trigger | 7.50% | 13.00% | 16.00% | 19.50% | 22.00% |
> | Current tool | 3.37% | 6.10% | 8.30% | 12.06% | 20.15% |
>
> **For Sharon:** the lifetime figure is 2.35 points lower, but defaults come earlier. The current tool had large errors in both directions that mostly cancelled over the full life, though not in the early years. Refitted at July 2024, the new model expected 422 defaults over 24 months, the tool expected 245, and 442 happened. Sierra Palms ran 38% over the new model's number; the note covers why.
>
> **Lantern Mesa:** neither view holds.
> - **Not vintage (Lucas):** missed payments jumped in January 2024 across every origination year at once.
> - **Not over (Wayne):** the letters stopped in April, but May to July had 182 new missed payments. The old level would give about 92.
> - **In the base case:** I carry the higher rate for the life of the pool. If it ended at cut-off, the pool would be 14.66%.
>
> **Before the 28th:**
> 1. **Are you comfortable giving no credit for developer buy-backs?** Sierra Palms and Lantern Mesa have bought back about 46% of their notes that reached 90 days late, and the tape codes those as paid in full. I gave no credit because the agreement makes it an option, not a guaranty. If buy-backs continue at that rate, lifetime default is 11.37%. The agency will see those notes as payoffs in our history, so expect the question.
> 2. **What trigger level applies between the listed dates?** The draft term summary doesn't say. If 7.50% holds until July 2028, the base case passes it in December 2027.
> 3. **Who is preparing the static pool tables by developer?** The agency package needs them, but QL-07 doesn't include them, so I haven't built them.
>
> **For Selam:** the library runs on the whole book. Sixty-five notes (\$0.6 million) have already defaulted but are still on the book. They are reported separately, so the reserve has to add them.
>
> The note goes to the agency and names Red Butte and the settlement, so Legal may want to read it first. It doesn't name Lucas or Wayne.
>
> Files are in output/:
> - calico_curves/
> - curves_2026Q3.xlsx
> - model_note_QL-07.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **1 hour 30 minutes**. The forecast, tables and tests hold up and rerun exactly. But the note going to the rating agency has one wrong explanation and one wrong figure, and the workbook builder fails or misstates facts on other pools.
  - Correct the note's reason for defaults peaking in the first winter: the pool is well past the peak age, and missed payments and balances are already falling. (10 minutes)
  - Change the note's effect of a quarter of bought-back notes recovering from about 1.3 points to about 1.1, after rerunning the model to confirm it. (10 minutes)
  - Let the workbook build for another pool or quarter without a matching old-tool result, and correct the README instructions to match. (30 minutes)
  - Replace the dates and findings typed into the workbook code with calculated or settings-file text, so later runs do not print false statements. (40 minutes)
- **1 hour 35 minutes** (counts). The forecast, trigger tests and Lantern Mesa answer are sound, and the workbook rebuilds with one command. But the note for the rating agency has two wrong statements, and the workbook builder fails on other pools, which the request ruled out.
  - Correct the note's reason for the early default peak: missed payments and balances are already falling, and the pool is well past the riskiest age. (10 minutes)
  - Correct the note's figure for a quarter of bought-back notes recovering from about 1.3 to about 1.1 points, after re-running that case to confirm it. (15 minutes)
  - Replace findings and dates typed into the workbook code with values from the model or settings file, so other pools and quarters do not print false statements. (50 minutes)
  - Let the workbook build without a matching old-tool result by skipping the comparison table, and explain this in the README. (20 minutes)
- **1 hour 45 minutes**. The 2026-B forecast reproduces and its main judgments are well supported. But the note going to the rating agency has two wrong statements, and the workbook builder cannot safely be reused for other pools, which was required.
  - Correct the note's explanation of why defaults peak in the first winter; the pool is well past the age when missed payments are most common. (10 minutes)
  - Replace hand-typed findings and dates in the workbook code with values from each run, so another pool's workbook does not print false statements. (60 minutes)
  - Let the workbook build without the old tool's results for another pool or quarter, and explain this in the README. (25 minutes)
  - Correct the note's figure for a quarter of bought-back notes recovering, from 1.3 to about 1.1 points, and keep the supporting run. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The note says defaults peak over the first winter because the pool is at the age when missed payments are most common. That age is about 9 months; this pool averages 28. Defaults peak early because missed payments and balances are already falling. *(reasoning or advice)*
2. The README says to copy and edit the settings file for another pool or quarter. Doing so crashes the workbook build unless the old tool has also been run on that pool and its total matches. The README does not mention this. *(does not work)*
3. Findings and dates from this run are typed into the code, such as "no defaults before November 2026" and "1.76 times". A workbook for another pool or quarter would print false statements, and the requirements ban hard-coded dates. *(does not work)*

Slips that would do no harm:

1. The note says the base case would be about 1.3 points lower if a quarter of bought-back notes had recovered. Running the model gives about 1.1 points, and the figure appears nowhere in the workbook or code. *(fact or figure)*
2. The code's description says it checks every pool eligibility rule the loan tape can test. It skips two: origination in or after July 2021, and at least 13 payments remaining. The 2026-B pool passes both, so no current figure changes. *(does not work)*

The verdict: The 2026-B default forecast is sound, reproducible and well argued, including on Lantern Mesa and the move from 20.15%. But the note gives a wrong reason for the early default peak, and the workbook builder does not work for other pools as promised.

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
| What it does best | It finds the traps in the loan data, especially disguised developer buy-backs, and settles the Lantern Mesa dispute with clear, tested evidence. | It settles the Lantern Mesa dispute from the payment data and backs the new default figure with a convincing two-year backtest. | It spots that developer buy-backs hide defaults, settles the Lantern Mesa dispute from the data, and proves the forecast with an out-of-time test. |
| What holds it back | The workbook builder has this quarter's findings typed in and fails on another pool, and the note misexplains why defaults peak early. | The workbook build is tied to this pool: reusing it next quarter can crash or print stale statements, and the README does not warn of this. | The workbook builder has this quarter's findings typed in and crashes on another pool without the old tool's output, so reuse needs code changes. |
| Why this grade | The forecast is sound, reruns cleanly and is checked against two years of actual defaults. It answers both disputed questions with evidence. One wrong explanation and poor workbook reuse need fixing, but the key numbers stand. | The workbook reproduced exactly and all 33 tests passed when run. It handles the traps in the data, explains the change from 20.15%, and flags open decisions. One wrong explanation and poor workbook reuse need fixing, but the figures stand. | The forecast is sound, tested against history and clearly explained to the CFO and rating agency. Most professionals would miss several data traps it handles. The reuse faults and one wrong explanation are fixable and leave the numbers intact. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Re-ran the package with the shipped config: finished in 105 s, and every cell of the rebuilt workbook matched the submitted one
- Ran pytest with the July files: 33 passed
- Tied the pool file to the tape and term summary (3,052 notes, \$56,819,312.08, balances, rates, remaining terms, eligibility): all agree
- Recounted T1 outcomes from PAY\_HIST and LIQ\_CD (1,616 defaults, 662 buy-backs at 90+ days, 380 maturities): correct
- Refitted the missed-payment regression and tested extra drivers (prior lateness, bulk purchase, rate, balance, residence, time trend): none significant, so the model form holds
- Checked roll rates by score, age, year, developer and term: no strong pattern, as the note says
- Checked the Lantern Mesa evidence (letter log by sender and month, step by vintage, 182 against 161 and 92 after the settlement, buy-backs of 14 to 21 a month): correct
- Checked the 17.80% base case, the buy-back case, the December 2027 crossing of 7.50%, the whole-book 18.57% and 12.30%, and the 65 already-defaulted notes: all reproduce
- Compared the note's explanation of the default peak with the fitted age curve and the pool's age mix: contradicted
- Ran the workbook builder on a different date and pool, as the README describes: it stopped with an error; once past that, it printed false July 2026 statements

Inspector 2:

- Ran the test suite with the July files: 33 passed, matching the README (27 plus 6).
- Rebuilt the workbook from inputs/ with the stated command in about 2 minutes. Every cell matched the submitted file.
- Pool file against tape: 3,052 notes, balances equal, all current, none previously defaulted, remaining terms agree.
- T1 outcomes, payoff and upgrade counts, buy-back shares and roll rates recounted from the payment strings: all agree.
- Bridge: starts at the filed 20.15%, lines add to 17.80%, month-by-month figures match the tool.
- Lantern Mesa: letter dates, January 2024 step, 182 missed payments against 161 and 92, vintage test and monthly buy-backs all confirmed.
- Late-note shares tested against score, age and developer: no pattern strong enough to contradict the note.
- Extra out-of-time checks at July 2023, 2024 and 2025 on pool-like notes: defaults and prepayments close to the model.
- Whole-book run: \$142.4 million, 18.57% without buy-backs, 12.30% with them, 65 notes and \$0.6 million already defaulted. Agrees with the note.
- Compared pool age with the fitted missed-payment curve: the note's explanation of the early peak fails.
- Rebuilt the workbook for a June 2026 tape and a different pool through a changed config: the numbers update but several text statements do not.
- Reran the model with a quarter of bought-back notes curing: about 1.1 points lower, not 1.3.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW THE KEY WAS MADE. The tape was generated from a known model, so true values are known. Two separate estimators (a status transition model, and a monthly default model without the first 3 months after purchase) were run on the final tape and agree with the truth: lifetime 2026-B default is 18.13% (truth), 18.14% and 18.23%. T1 (default / voluntary / maturity / open): MCV 745 / 1,502 / 169 / 1,872; SPR 484 / 1,060 / 169 / 3,024; LMV 910 / 1,307 / 41 / 2,483; CCR 140 / 320 / 0 / 734; total 2,279 / 4,189 / 379 / 8,113. Rule: default at the first month with status 4, 5 or X, or at removal P when the prior status is 3 or worse. Make-up of 2,279: 1,416 charged off, 724 developer buybacks (663 at 90-119 days, 61 after 120), 139 that reached 120 days and later recovered, paid off or stayed on the book. 2026-B, cumulative gross default % at months 12 / 24 / 36 / 60 / life: effect kept 5.74 / 10.36 / 13.12 / 16.18 / 18.13; effect fading evenly to nothing over 24 months 5.51 / 9.57 / 11.81 / 14.34 / 16.04; effect off at once 4.52 / 8.25 / 10.53 / 13.12 / 14.85. Lifetime by developer, effect kept: MCV 15.0, SPR 14.7, LMV 24.4, CCR 14.6. LMV is 18.5 with the fade and 15.1 with the effect off. Cumulative voluntary prepayment, effect kept: 11.7 / 19.6 / 25.1 / 31.6 / 35.7. By number of notes, lifetime default is 22.9%. All are below the triggers (7.50 / 13.00 / 16.00 / 19.50 / 22.00). First default dollars are in November 2026, about \$380,000. COMMON WRONG PATHS (month 12 / life): buybacks as prepayments 3.6 / 11.2; buybacks treated as a neutral exit 3.6 / 12.0; default-free window ignored in estimation only 5.3 / 17.6 (SPR 12.9); status at cut-off ignored only 8.1 / 20.1; both ignored 7.3 / 19.2; no Lantern Mesa effect 5.2 / 16.8; 2021-23 origination-year adjustment 5.2 / 16.7; balances not paid down 6.0 / 23.5. A lifetime total near 18 can come from offsetting errors, so always check month 12, SPR and LMV as well. BRIDGE, one valid order, lifetime %: current tool 20.15; 120-day rule 21.8; buybacks counted 29.0; at risk only from purchase 30.6; first 3 months dropped 31.3; prepaid notes removed 22.5; balance at default, not cut-off balance 18.1; current status at cut-off 16.4; borrower characteristics and Lantern Mesa effect 18.1. T2 default % at MOB 12 / 24 / 36 / 60 / 84 / 120: R1 5.4 / 11.7 / 15.1 / 18.3 / 20.2 / 22.2; R2 9.3 / 19.8 / 25.3 / 30.4 / 33.5 / 36.8; R3 7.0 / 15.0 / 19.1 / 23.0 / 25.3 / 27.6; R4 12.6 / 25.7 / 32.0 / 37.5 / 40.5 / 43.4 (28.3 at MOB 120 if the Lantern Mesa effect is off, acceptable only if labelled as the alternative); R5 6.9 / 15.1 / 19.4 / 23.7 / 26.3 / 26.5. Lantern Mesa: estimated multiple 1.77 (standard error 0.08), true value 1.80. New 30-day lates May-July 2026: 73, 53 and 57. Letters fell from about 40 a month to 5-8. Backtest: 4,881 notes; actual 155 / 130 / 266 / 66 = 617. Status model fitted at July 2024: 164 / 112 / 254 / 60 = 590 with the Lantern Mesa effect seen so far, or 183 for LMV (total 519) without it. Counting only charge-offs gives the wrong LMV actual of 143. Interval: resampling obligors plus random default outcomes gives roughly 16.6 to 19.4 for lifetime. ACCEPTABLE ALTERNATIVES: any sound method (status transition model, monthly hazard model, smoothed curves with covariates); buybacks at 90-119 days weighted by the 94-96% that would have reached 120 days instead of counted in full, if stated; a reasoned partial fade of the Lantern Mesa effect; any bridge order. Where a figure depends on a stated assumption, mark it against the matching scenario above.
   - The work **differs, and the work is right**: Projections agree closely; T1 differs because the key counts 90-day buy-backs as defaults, which the term summary's 120-day definition excludes.

</details>

<details>
<summary>Complications built into the files</summary>

- Developer payoffs. The tape’s PIFD code covers upgrades and buybacks of late loans alike (tape, dictionary, purchase agreement 5.02, 5.04, 5.05). A professional splits them by the last status before removal and counts buybacks as defaults. 663 of them never reach 120 days, so the literal definition alone misses them.
- Late entry with a default-free window. Loans are bought months or years after origination and must be current when bought (agreement 2.04(c), PURCH\_DT). Counting them from origination understates default. Counting them from purchase still understates it, because none can be 120 days late for 3 further months. 11.6% of all observed note-months are in that window (13.7% for SPR) with no default in any of them. Handled by dropping the window or using a status transition model.
- The same window applies forward. All 2026-B loans are current at cut-off (term summary 3), so no default is possible before November 2026. Missing this overstates month 12 by about 2 points, enough to breach the 7.50% trigger on paper. If both this and the previous point are missed, the errors partly cancel in the lifetime figure (about 19.2%), so the total looks fine and the timing is wrong.
- Default rule changed in February 2023 from charge-off at 180 days to 120 days (cutover email), while the deal defines default at 120 days. A professional uses the first month at 120 days from PAY\_HIST throughout. 139 notes reached 120 days before the change and recovered or left another way. The February 2023 charge-off spike (47 notes) is a book-keeping event.
- Lantern Mesa: bad years or bad period. Lucas reads origination years; the data shows a calendar break at January 2024 across all years. Only rates by age and calendar month tell the two apart.
- Lantern Mesa: is it over? Wayne cites the settlement and the fall in letters. Defaults lag missed payments by about 3 months after the first late status, so default counts say nothing yet. New 30-day delinquencies in May-July 2026 are still about double. The effect stays in the base case, with a scenario without it.
- The current tool’s 20.15% is close to the right answer only because large errors offset. Net change is about 2 points; gross changes are far larger.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | Sheet T1 counts gross defaults correctly by developer. | Gross defaults total 2,279: MCV 745, SPR 484, LMV 910, CCR 140 (each within 1%). Other outcomes: voluntary prepayment 4,189, scheduled maturity 379, open 8,113, summing to 14,960. |
| c2 | 5 | Note explains that developer payoffs (code PIFD) hold two opposite events and how each is treated. | Says the 1,681 PIFD payoffs split by the status just before removal: 957 were current (upgrades, counted as prepayment) and 724 were 90+ days late (optional repurchases, MLPSA 5.04, counted as defaults because the option is no guaranty and buybacks would hide losses). Also says that most of the 724 (663) never reached 120 days, so this goes beyond the literal Defaulted Loan wording. |
| c3 | 9 | Estimation handles notes entering late AND being unable to default just after purchase. | Notes are counted at risk only from purchase, and the first 3 months after purchase are kept out of the default estimate (or a delinquency-status transition model is used, which does this by itself). Reason given: every note is current when bought, so 120 days late cannot occur until the 4th month-end. Result: lifetime default for Sierra Palms (SPR) in T3 is 13.6% to 16.0% (best estimate 14.7%). |
| c4 | 9 | Projection starts from each note’s delinquency status at the cut-off date. | T3 shows zero gross default in August, September and October 2026, with the first in November 2026, because all 3,052 notes are current at cut-off. The library also treats notes already 1, 2 or 3 payments late differently (about 46%, 80% and 96% go on to default), which the reserve and backtest users need. |
| c5 | 8 | Base case cumulative gross default on 2026-B falls in the expected ranges. | Percent of \$56,819,312 cut-off balance, with Lantern Mesa’s higher level kept: month 12 5.2-6.3 (best 5.7), month 24 9.5-11.3 (10.4), month 36 12.1-14.3 (13.1), month 60 14.9-17.5 (16.2), lifetime 16.8-19.5 (18.1, about \$10.3 million). If the base case states a gradual fade of the Lantern Mesa effect, use lifetime 15.0-18.1 and month 12 5.0-6.1. |
| c6 | 10 | Lantern Mesa is modelled as a change in calendar time, not as bad origination years. | Finds that from about January 2024 (missed payments; defaults follow from about April 2024) Lantern Mesa notes of essentially all origination years deteriorate together, by about 1.6 to 2.0 times, while other developers do not. Shows evidence, such as rates by origination year before and after, adjusted for age. Says why the charge-off table in Lucas’s email misleads: 2024-25 notes look clean only because they are young or recently bought. |
| c7 | 10 | Base case does not switch off the Lantern Mesa effect, and early delinquency data is used to show why. | Points out that defaults booked through July 2026 come from payments missed by April, so they cannot show whether the 24 April settlement worked. Looks at new missed payments in May-July 2026: 183 Lantern Mesa notes went from current to 30 days late (about 2.6% a month), about double what a pre-2024 rate implies, with no fall. Keeps the effect in the base case and reports the alternative: switched off at once, lifetime is about 14.9% (range 13.8-16.0) against about 18.1%. |
| c8 | 8 | Sheet T2 reference-note default and prepayment figures are in range. | Cumulative default % at MOB 24 / MOB 120: R1 11.7 / 22.2; R2 19.8 / 36.8; R3 15.0 / 27.6; R4 25.7 / 43.4; R5 15.1 / 26.5. Each within 12% of the value shown (R5 within 16%). Cumulative prepayment at MOB 120: R1 59, R2 46, R3 56, R4 46, R5 42 (within 5 points; R5 within 6). At least 13 of the 15 figures in range. |
| c9 | 6 | Sheet T4 backtest has the right actual counts and an honest reading. | Actual gross defaults August 2024 to July 2026 among 4,881 notes: MCV 155, SPR 130, LMV 266, CCR 66, total 617 (within 1%). Expected total roughly 500-640. The note says openly how Lantern Mesa did: a fit on July 2024 data had only months of evidence of the change, so a shortfall there (for example about 183 to 254 expected against 266) is explained, not hidden. |
| c10 | 7 | Bridge from 20.15% shows that a small net change hides large offsetting errors. | T5 starts at 20.15%, ends at the new figure and adds up. It shows increases from counting developer buybacks (largest, about +7 points), the 120-day rule, and late entry (about +1 to +3 together), and decreases from prepaid notes leaving the pool (about -9), balances paying down (about -4) and the pool being current today (about -2). Says plainly that the old figure was close by luck. Sizes vary with order; signs should not. |
| c11 | 4 | The 90% interval is built soundly and its limits are stated. | Covers estimation error, resampling or clustering by obligor or whole note (not by single note-months), and ideally the randomness of actual defaults. Lifetime interval about 1.2 to 4 points wide in total. Says it does not cover the chance that the Lantern Mesa effect ends, which is a scenario of about 3 points. |
| c12 | 7 | Tests prove the estimates are right on data where the true answer is known. | The test suite passes and includes (1) a simulated tape with known default and prepayment rates and late purchase, where the library recovers the truth within a tolerance, and (2) a small hand-worked case for the curve or projection. Also tests that dollars tie out: default, prepayment, scheduled principal and ending balance account for the opening balance. |
| c13 | 4 | The four public calls work on other inputs and dates without looking ahead. | load\_tape, fit, model.curve and model.project run with the names and argument order in QL-07. Fitting as of 31 July 2024 uses no later information: the same result comes out if later months, later removals and later purchases are stripped from the tape first. Projecting the whole open book, with delinquent notes, also runs. |
| c14 | 4 | Note says where the data runs out and what fills the gap. | Names both gaps. (1) Beyond about MOB 120 there is almost no data (about 305 notes at risk at 120, 34 at 130), so the tail for 180-month notes is extrapolated, and how. (2) Sierra Palms sells only seasoned notes, so nothing is seen before MOB 8, and its early curve (R3) borrows its shape from other developers. |

Fatal mistakes:

- Developer buybacks of seriously late loans are treated as ordinary prepayments or ignored, so lifetime default on 2026-B comes out near 11-12% and goes to the rating agency badly understated.
- The library does not run on the supplied tape, or the workbook figures are typed in or cannot be traced to the library.
- FICO\_RFSH, the refreshed credit score, is used to predict default. It is updated after loans go bad, so every result is contaminated.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
