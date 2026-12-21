# Value Quillon's relative TSR stock awards

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Financial Quantitative Analysts](../README.md) › everyday assignment for O\*NET task 15997

> **O\*NET task:** Apply mathematical or statistical techniques to address practical issues in finance, such as derivative valuation, securities trading, risk management, or financial market regulation.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Run a Monte Carlo simulation to find the grant-date fair value of a photonics company's performance stock awards and prepare the client's valuation exhibits. |
|:---|:---|
| Employer (invented) | Haldane Merritt Valuation Services, San Francisco, CA |
| To hand over | Excel exhibit workbook and simulation script |
| Time a person needs from scratch | **18 hours** (three estimates: 16, 18, 18) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 17 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Melissa Vega  
> **To:** Jesse Nichols  
> **Cc:** Brandon Richardson, Jerry Valdez  
> **Date:** Tuesday, October 13, 2026, 8:17 AM  
> **Subject:** Quillon FY27 PSUs: need the grant-date fair value
>
> Jesse,
>
> Please run the grant-date fair value of Quillon Photonics' FY27 relative TSR PSUs (HM-26-41873). They book the first expense in the September quarter, and their auditors will want our exhibits.
>
> Everything is in the folder: award agreement, grant schedule, price history, Treasury curve, and Brandon's email with the client's answers. Follow FI-12 v4.2, also in there.
>
> I need two things:
>
> 1. The exhibit workbook (.xlsx), Exhibits 1 to 7 per FI-12, with the support tabs behind them. Exhibit 1 should give the fair value per target unit and the aggregate on target units: each Section 16 officer, the officers in total, everyone else, and the grand total. It goes to Roy Cook at Quillon and then to the auditors, so make it client-ready.
>
> 2. The simulation script (Python or R). It should run against the files as they sit in the folder. Jerry is doing the second review and will rerun it.
>
> No report letter. Brandon is writing that and will lift the numbers from your exhibits.
>
> I need both by end of day Thursday so Jerry has Friday.
>
> Melissa
>
> Melissa Vega  
> Director, Financial Instruments  
> Haldane Merritt Valuation Services, San Francisco

Files that came with it ([all of them as text](inputs-as-text.md)):

- [HM\_FI-12\_market\_condition\_awards.pdf](inputs/HM_FI-12_market_condition_awards.pdf) · PDF, 5 KB
- [QLLN\_peer\_price\_history.xlsx](inputs/QLLN_peer_price_history.xlsx) · Excel workbook, 204 KB
- [Quillon\_FY27\_PSU\_Award\_Agreement.docx](inputs/Quillon_FY27_PSU_Award_Agreement.docx) · Word document, 41 KB
- [Quillon\_FY27\_PSU\_grant\_schedule.xlsx](inputs/Quillon_FY27_PSU_grant_schedule.xlsx) · Excel workbook, 9 KB
- [Richardson\_Quillon\_client\_answers.eml](inputs/Richardson_Quillon_client_answers.eml) · email, 2 KB
- [treasury\_par\_yield\_curve\_2026-09.csv](inputs/treasury_par_yield_curve_2026-09.csv) · CSV table, 2 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Quillon\_FY27\_PSU\_exhibits.xlsx](output/Quillon_FY27_PSU_exhibits.xlsx) · Excel workbook, 538 KB
- [Quillon\_FY27\_PSU\_simulation.py](output/Quillon_FY27_PSU_simulation.py) · Python code, 16 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Melissa,
>
> The Quillon exhibit workbook and the simulation script are ready for Jerry. The grant-date fair value is **\$113.08 per target unit**, 130.85% of the \$86.42 close.
>
> | | Target PSUs | Aggregate fair value |
> |---|---|---|
> | Section 16 officers (8, shown individually in Exhibit 1) | 145,550 | \$16,458,794 |
> | All other grantees (27) | 94,800 | \$10,719,984 |
> | **Grand total (35)** | **240,350** | **\$27,178,778** |
>
> **Why it is above the stock price:** Roy or the auditors will likely ask. The average payout is only 95.6%, but payouts reach 200% and tend to be larger when Quillon's share price is higher. Exhibit 6 splits the two effects.
>
> **Treatment of the award**
> - **Peers:** Velden is out, leaving 17 peers and 18 ranked companies. Isotera uses its history since March 2024 and is footnoted.
> - **Dividends:** No dividend yield is deducted, because dividend equivalents are credited as extra PSUs.
> - **Withdrawn grant:** The VP, Customer Engineering award is excluded.
> - **FI-12:** There are no departures, and all checks pass. The standard error is 0.06% of fair value, and the second seed is within 0.13%. The largest sensitivity move is about 2%, from the correlation shifts.
>
> **For Jerry:** The run is 2,000,000 paths and took about 2.5 minutes here. I reran the script in a copy of the folder and it matched every pasted figure. A separately coded version gave \$113.05, within simulation error. To rerun and compare, put both files in the engagement folder and use:  
> `python Quillon_FY27_PSU_simulation.py --check Quillon_FY27_PSU_exhibits.xlsx`
>
> **Questions for Quillon**
> 1. When was the dividend with the August 24 ex-date paid? I assumed before September 14. Section 4 credits dividends by payment date, so a later date would add about \$0.13 per unit, or \$31,000 in total.
> 2. Does anything in the 2021 Equity Incentive Plan conflict with the award agreement? The Plan controls if so, and it wasn't in the folder. Exhibit 2 says it was not provided.
>
> **Before it goes to Roy:** Exhibit 3 cites FI-12 v4.2 by name and names Nicole and Roy as the source of the client confirmations. Tab S1 lists every grant by title, without employee IDs. Please confirm you're comfortable with both.
>
> Files are in output/:
> - Quillon_FY27_PSU_exhibits.xlsx
> - Quillon_FY27_PSU_simulation.py
>
> Jesse

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I reran the script on the supplied files and it reproduced every pasted figure, including \$113.08 per unit and the \$27,178,778 total. The award terms, firm standard and excluded grant are handled correctly, and the exhibits look client-ready.
- **Nothing** (counts). I reran the script on the supplied files and it matched every figure in the workbook. The award terms, peer removal, withdrawn grant and house rules are handled correctly, and the exhibits are clear enough to send to the client.
- **Nothing**. The value follows the award terms and the firm's standard. Rerunning the script on the supplied files reproduced every figure in the workbook. All seven exhibits are complete, readable and fit to send to the client.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The workbook values each target unit at \$113.08, about \$27.2 million in total, and follows the award terms and the firm's standard. The script reran on the supplied files and matched every pasted figure. No mistakes were found.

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
| What it does best | Correct \$113.08 fair value, with inputs on live formulas and a script that reruns from the folder and checks itself against the workbook. | The \$113.08 value is correct under the firm's standard, and the script reran on the source files and matched every figure in the workbook. | The valuation follows the award terms and house standard correctly, and the script reran to reproduce every pasted figure in the workbook. |
| What holds it back | The full two-million-path run with all sensitivities takes several minutes, and the support tabs make a long print-out. | The workbook prints to 66 pages with long support tabs, and a few explanatory notes are terse for a client reader. | The workbook prints to 66 pages, mostly raw price data, and a few exhibit notes are terse for a client reader. |
| Why this grade | Every trap in the files is handled: the acquired peer, the withdrawn grant, the late-listed company, dividends and the negative-return cap. All seven exhibits are complete and client-ready, and the reviewer can rerun and reconcile the numbers easily. | It handles every trap in the files: the withdrawn grant, the acquired peer, the short-history peer and the negative-return cap. All seven exhibits are clean and formula-driven, and the second reviewer can reproduce every number exactly. | The fair value of \$113.08 is correctly built, the excluded grant and acquired peer are handled properly, inputs are live formulas, and a full rerun matched all figures. Most professionals would leave more for the reviewer to fix. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The script runs on the supplied files and reproduces every figure in the workbook. The award terms, peer group, excluded grant and house method are followed, the exhibits are client-ready, and open client questions are small and flagged.
- **Nothing** (counts). The value follows the award terms and the firm's standard. I reran the script on the supplied files and it matched every pasted figure. The exhibits are complete and client-ready, and the open questions barely move the number.
- **Nothing**. The award terms, peer group, dividends and firm settings are applied correctly. Rerunning the script reproduced every figure, including \$113.08 per unit. The exhibits are complete and presentable, and the open questions are minor and clearly flagged.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The work values each award unit at \$113.08, about \$27.2 million in total, following the award terms and the firm's standard. The script reran cleanly and matched every pasted figure in the workbook. No mistakes were found.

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
| What it does best | The \$113.08 value follows every award term and house setting, and the script reproduced all 295 pasted figures when I reran it. | The script runs on the untouched source files and reproduces every pasted figure, with live formulas behind all the market inputs. | The valuation follows every award term and firm setting, and rerunning the script reproduced all 295 pasted figures and the Exhibit 1 totals exactly. |
| What holds it back | The client-bound exhibits still name an internal practice standard and client staff, leaving Melissa a small decision before release. | Internal standard and named client contacts appear in a client-facing exhibit, leaving Melissa a small clean-up decision before release. | The client-ready exhibits still name an internal practice standard and client staff, leaving the director to decide whether to remove them before sending. |
| Why this grade | The valuation is right, live formulas sit behind the inputs, and all required checks and sensitivities are shown. The script reruns cleanly, and the message explains the surprising result and raises sensible open questions. | The value is right and follows the firm's standard. My rerun matched all 295 pasted figures. The withdrawn grant, acquired peer and dividend terms are handled correctly, and the exhibits are clean enough for client and auditors. | The number is right, the traps in the files were handled, and the script reran cleanly with every figure matching. Exhibits are clear and auditor-ready, and the message raises sensible open questions with their dollar effect. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Worked out term (1,020 days, 2.7945 years), par yield 3.5297% and continuous rate 3.4989% from the Treasury file: match Exhibit 3
- Checked the beginning averaging window (June 2 to June 30, 2026, 20 closes), lookback start (Nov 29, 2023), 698 returns and 621 for Isotera: correct
- Compared tabs S2, S3 and S4 with the source files cell by cell: no differences
- Checked adjusted closes against the corporate actions (dividends and the Lumacore split): consistent on every ex-date
- Ran the script on copies of the files with --check: 295 pasted figures and 4 Exhibit 1 figures all agree; run time 139 seconds
- Wrote a separate simulation of the payoff (1,000,000 paths, different seed): \$113.10 with standard error of about \$0.15, against \$113.08; average payout 95.7% against 95.6%
- Checked payoff terms against Exhibit A: percentile formula, 25/55/80 table, interpolation, negative TSR limit, Velden removed, 18 ranked: correct
- Recalculated the whole workbook in LibreOffice: no values changed and no error cells
- Checked grant totals: officers 145,550, others 94,800, total 240,350, withdrawn line excluded; aggregates \$16,458,794, \$10,719,984 and \$27,178,778 are right
- Checked the FI-12 exhibit set, tolerances and six sensitivities: all present, correctly run and labeled with seed and path count
- Checked the message's figures, including the late-dividend effect of about \$0.13 per unit and \$31,000: correct
- Viewed the page images of Exhibits 1 to 7: readable, nothing cut off or overlapping

Inspector 2:

- Reran the script in a copy of the folder with --check: exit code 0, all 295 pasted figures and 4 Exhibit 1 figures agree, run time 140 seconds.
- Wrote a separate simulation (1,000,000 paths, different seed): \$113.17 with s.e. 0.14, against \$113.08 submitted. Average payout 95.6% in both.
- Reran all six sensitivities independently: 115.01, 111.42, 110.87, 115.38, 113.36 and 112.97, all within simulation error of Exhibit 7.
- Recomputed term (1,020 days, 2.7945 years), par yield (3.5297%) and continuous rate (3.4989%): all match Exhibit 3.
- Recomputed the June 2 to June 30, 2026 beginning averages, TSR to date, volatilities, correlations and smallest eigenvalue (0.2627) from the source prices: all match.
- Rebuilt adjusted closes from closes and corporate actions, including the Lumacore split: they match the price file to rounding.
- Compared support tabs S1 to S5 with the source files: prices, corporate actions, curve and grant lines are identical.
- Checked award terms against the agreement: percentile formula, payout table, negative TSR limit, Velden removal, dividend equivalents and final-close valuation are all modeled correctly.
- Checked aggregates: 8 officers with 145,550 units, 27 others with 94,800, total 240,350 and \$27,178,778. The withdrawn grant is excluded.
- Recalculated the whole workbook in LibreOffice: no differences from stored values and no error cells.
- Checked FI-12 requirements: Exhibits 1 to 7, live formulas for inputs, seed and path labels, all tolerance checks and the Isotera footnote are present.
- Checked the message: its figures agree with the workbook, and the \$0.13 per unit and \$31,000 dividend-timing effect is right.
- Viewed the page images of Exhibits 1 to 7, S1 and the first S3 page: legible, with no cut-off or overlapping content.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Fair value per target unit is about \$113.1 (2,000,000-path runs gave 113.12 and 113.04; independent code gave 112.95 +/- 0.13), roughly 131% of the \$86.42 grant-date close. Sound runs of 250,000+ paths should land near \$112.4 to \$113.8.
   - The work **agrees**
2. Remaining term is 1,020 days from 9/14/2026 to 6/30/2029, or 2.7945 years. The 9/14/2026 curve (2 Yr 3.49%, 3 Yr 3.54%) interpolates to 3.530% bond-equivalent, or 3.499% continuous.
   - The work **agrees**
3. Quillon: beginning average \$81.91 (20 adjusted closes, 6/2/2026 to 6/30/2026), TSR to date +5.5%, volatility 38.1% over the lookback from 11/29/2023 (698 returns). It ranks 7th of 18 at the grant date.
   - The work **agrees**
4. The peer group is 17 companies: Velden is removed under A-7(a), so N = 18 including Quillon. Isotera uses its shorter history from 3/21/2024 (621 returns, volatility 48.2%). Peer volatilities run from 22.9% (DNMT) to 48.3% (NVPX); average pairwise correlation is 0.44 and the matrix is positive definite.
   - The work **agrees**
5. No dividend-yield deduction in the payoff, because Section 4 credits dividend equivalents as extra PSUs on the same terms.
   - The work **agrees**
6. Simulated payout: average about 96% of target, zero payout in about 27% of paths, maximum 200% in about 21%; the A-6 negative TSR limit binds in about 10%.
   - The work **agrees**
7. Aggregate on 240,350 target units granted (withdrawn 2,600-unit award PSU27-032 excluded) is about \$27.2 million: Section 16 officers 145,550 units, about \$16.5 million (CEO 54,200 units, about \$6.13 million); everyone else 94,800 units, about \$10.7 million.
   - The work **agrees**
8. Sensitivities: volatilities x1.10 about \$115.2, x0.90 about \$111.5; correlations +0.10 about \$110.9, -0.10 about \$115.5; rate +/-50 bp moves the value by well under \$1.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
