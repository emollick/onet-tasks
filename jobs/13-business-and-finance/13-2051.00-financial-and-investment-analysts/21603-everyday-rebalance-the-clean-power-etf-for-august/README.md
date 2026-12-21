# Rebalance the clean power ETF for August

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Financial and Investment Analysts](../README.md) › everyday assignment for O\*NET task 21603

> **O\*NET task:** Specialize in green financial instruments, such as socially responsible mutual funds or exchange-traded funds (ETF) that are comprised of green companies.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Run a clean energy ETF's quarterly rebalance: screen 84 companies against the fund's green rules, set target weights, and produce the trade list and order file. |
|:---|:---|
| Employer (invented) | Corlears Asset Management LLC, New York, NY |
| To hand over | Excel rebalance workbook and CSV order file |
| Time a person needs from scratch | **9 hours** (three estimates: 9, 9, 11) |
| Left for a person after the AI | **45 minutes**, so 91.7% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 45 minutes, 45 minutes, 50 minutes) |
| Mistakes that matter | **1** |
| The AI worked for | 10 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **MEMO**
>
> **To:** Steven Hughes, Investment Analyst  
> **From:** Virginia Huang, Portfolio Manager, Corlears Asset Management LLC  
> **Cc:** Floyd Phillips (Trading), Beatriz Burke (Research)  
> **Date:** Monday, August 17, 2026  
> **Re:** CCPG August rebalance
>
> Steven,
>
> Please run the August rebalance of the Clean Power & Grid ETF. The reference date was July 31, we price off last Friday's close (August 14), and Floyd trades on the close this Friday, August 21. I need the files by end of day Tuesday. The Investment Committee signs off Wednesday at 10:00.
>
> Send me two files:
>
> 1. **CCPG_rebalance_2026-08.xlsx**, with these tabs:
>    - **Changes:** the names coming in and going out, with a one-line reason for each. Put this first, because Jacqueline Rios will open it in the committee meeting.
>    - **Screen:** every name in the universe, with its result and the reason.
>    - **Target portfolio:** the 40 names with rank, tier, segment, current weight, target weight and target shares.
>    - **Trades:** every order, with its value and percent of ADTV, and the estimated gain or loss on each sale. Floyd uses the gains to decide what goes out in kind.
>    - **Checks:** the section 9 limits, turnover, and the before and after green profile. The profile goes on the website.
>
>    Keep the formulas live from the screen through to the trades so that I can follow the numbers.
>
> 2. **CCPG_orders_2026-08-21.csv**, in the same layout as the May order file. Floyd loads it directly.
>
> Attached:
>
> - CCPG_construction_rules_v4.pdf
> - CPG_universe_2026-07-31.xlsx (vendor file, with corporate actions through August 14)
> - Green_revenue_log.xlsx (Beatriz's log)
> - Holdings_CCPG_2026-08-14.csv (custodian)
> - Prices_2026-08-14.csv
> - CCPG_orders_2026-05-15.csv
>
> There were no creations or redemptions between July 31 and August 14, so the names in the custodian file are the names we held on the reference date.
>
> Virginia

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CCPG\_construction\_rules\_v4.pdf](inputs/CCPG_construction_rules_v4.pdf) · PDF, 9 KB
- [CCPG\_orders\_2026-05-15.csv](inputs/CCPG_orders_2026-05-15.csv) · CSV table, 2 KB
- [CPG\_universe\_2026-07-31.xlsx](inputs/CPG_universe_2026-07-31.xlsx) · Excel workbook, 19 KB
- [Green\_revenue\_log.xlsx](inputs/Green_revenue_log.xlsx) · Excel workbook, 7 KB
- [Holdings\_CCPG\_2026-08-14.csv](inputs/Holdings_CCPG_2026-08-14.csv) · CSV table, 6 KB
- [Prices\_2026-08-14.csv](inputs/Prices_2026-08-14.csv) · CSV table, 2 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [CCPG\_orders\_2026-08-21.csv](output/CCPG_orders_2026-08-21.csv) · CSV table, 3 KB
- [CCPG\_rebalance\_2026-08.xlsx](output/CCPG_rebalance_2026-08.xlsx) · Excel workbook, 172 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Virginia,
>
> I've prepared the August rebalance workbook and Floyd's order file. Five names come in and five go out. The target portfolio passes every section 9 check, and one-way turnover is 9.8% of net assets.
>
> | In | Why | Out | Why |
> |---|---|---|---|
> | FNSC | Research puts green revenue at 38% | JHPV | UN Global Compact status is Fail |
> | MSGH | Now has 90 days of trading history | SWSI | Agreed to be acquired for cash |
> | AGHP | Rank 29 | QBHC | ADTV of \$1.6m is below the \$2.0m minimum |
> | BRVNY | Rank 33 | PNPC | Green revenue is 16.5% after it sold a unit |
> | CSMG | Fills the 40th place, rank 37 | AFCS | Rank 50, outside the buffer of 46 |
>
> **Checks**
> - **Tier 1:** 85.3% of net assets, against a minimum of 80%.
> - **Weights above 5%:** these sum to 36.0%, against a limit of 45%.
> - **Largest segment:** 21.1%, against a limit of 35%.
> - **Cash after trades:** 0.30% of net assets.
>
> **Green profile for the website**
> - **Weighted average green revenue** falls from 80.5% to 79.7%. FNSC coming in at 38% is the main reason.
> - **Carbon intensity** improves from 62.3 to 60.7 tonnes CO2e per \$ million of revenue.
>
> **To settle before Friday**
> 1. **Two orders are above 20% of ADTV.** The QBHC sale is \$1.45m, or 91% of ADTV. The BRVNY purchase is \$2.12m, or 45%. Both are in the order file at full size, market-on-close, as the rules require. Are you content with that for BRVNY? Spreading it over several days would depart from the rules.
> 2. **Which sales go in kind?** Sales show estimated gains of \$2.17m and losses of \$1.28m. QBHC, GHYD, TRVG and IBRRY make up \$1.90m of the gains. QBHC is the obvious first choice, because going in kind would also avoid the liquidity problem. The order file has all 45 orders, so Floyd should remove or cut any that go in kind before he loads it.
>
> **Points the committee may ask about**
> - **FNSC** depends on Beatriz's June determination (GR-139). The vendor still shows 19.5%, which would fail. Without her figure, IBVSY would come in instead.
> - **KAUS** is kept out by her 23.5% figure. The vendor's 26.5% would have passed.
> - **WXMB** is Tier 2 because the 52% determination has lapsed and the vendor shows 46.2%.
>
> HLGX now trades as TRVG, and the order file uses the new symbol. The SNFT split is reflected in the share counts. I took all ADRs as sponsored, because the vendor file doesn't say.
>
> The formulas are live from the Screen to the Trades. I added supporting tabs after your five for the rule parameters, the weight and position calculations, and the source data. The one-line reasons on Changes are typed, and the order file is a fixed copy of the Trades tab. If an input changes, both need updating.
>
> Files are in output/:
> - CCPG_rebalance_2026-08.xlsx
> - CCPG_orders_2026-08-21.csv

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 45 minutes | 1 | 0 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I reran the screening, weights and share counts from the source files, and all 45 orders matched exactly. Limits, turnover, gains and green figures also agree. Both files follow the requested layout, and the formulas are live.
- **Nothing** (counts). I rebuilt the rebalance separately from the source files. All 45 orders, the weights, limits, turnover, gains and green figures matched. The order file follows May's layout, and the reasons are clear enough for the committee.
- **Nothing**. I rebuilt the selection, weights and share counts from the source files and all 45 orders matched exactly. The order file follows May's layout, every requested tab is there, formulas are live, and all limits pass.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The rebalance is right and ready to use: the fund names, weights, all 45 orders and the green profile match an independent rebuild from the source files. The formulas update properly, the order file follows May's layout, and no mistakes were found.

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
| What it does best | It gets every trap right (stock split, renamed ticker, lapsed research figures, pending merger) and keeps formulas live from screen to trades. | All 45 orders match an independent rebuild from the rules, with every trap in the source files handled correctly and explained. | It applies every rule trap correctly (lapsed research, split, ticker change, merger, buffer, repeated capping) and keeps live formulas from screen to trades. |
| What holds it back | The one-line reasons on the Changes tab are typed text, so they would not update if the inputs changed. | The live formulas and helper tabs are dense, so following a number from screen to trade takes some effort. | The 90.8% and 45.2% of daily volume orders are flagged but get no practical comment, and the helper columns and tabs make the workbook dense. |
| Why this grade | The right 40 companies, weights and orders come out of a traceable workbook, the order file matches May's layout, and awkward data issues are handled and explained. Most professionals would slip somewhere or document less. | I rebuilt the portfolio from the rules and every order agreed. The split, renamed company, lapsed research figures and pending takeover were all handled correctly. The committee page is clear and the order file is ready to load. | The right names go in and out, weights and share counts follow the rules, all limits pass, and the order file matches May's layout. Most professionals would miss at least one trap in the data. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. All 45 orders match an independent recalculation, and the names, limits and layout follow the rules. The unmentioned cash effect matters only if sales are pulled, a choice the manager and trader make and would manage themselves.
- **Nothing** (the middle answer). Target weights, share counts and orders matched my recalculation from the source files, and the order file follows May's layout. The in-kind remark omits the cash effect, but a portfolio manager and trader would handle that when choosing.
- **Nothing**. An independent rebuild matched all 45 orders, the weights, gains and website figures. The order file works as delivered. The message omits that removing sales cuts purchase cash, but the manager and trader would handle that when choosing in-kind sales.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **45 minutes**. Add an in-kind entry to the workbook that shrinks the purchases and rechecks cash, produce a matching order file for QBHC, and rewrite the message's instruction to the trader.
- **45 minutes** (counts). Add a workbook calculation that resizes the orders for sales settled in shares, supply a matching QBHC-case order file, and rewrite the message's instruction to the trader.
- **50 minutes**. Add an in-kind input that lowers fund assets and resizes purchases, produce a matching QBHC-in-kind order file with cash rechecked, and rewrite the message's instruction to the trader.

### Confirmed mistakes

Mistakes that matter:

1. The message tells the trader to delete any sales settled in shares, but not that the purchases rely on that cash. Dropping just the QBHC sale leaves the fund about \$815,000 overdrawn; the purchases must be resized too. *(reasoning or advice)*

The verdict: The name selection, weights, 45 orders, limit checks and green figures are all correct and follow the fund's rules. The one flaw is the covering message's advice to delete some sales without resizing purchases, which would overdraw the fund.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | All 45 orders match an independent rebuild from the rules exactly, with live formulas running from the screen through to the trades. | Every selection, capped weight, share count and order matches an independent rebuild from the rules, with live formulas and each failure explained. | All 45 orders match an independent rebuild from the rules, and the workbook stays live from the screen through to the trades. |
| What holds it back | It tells the trader to delete sales settled in kind without warning that the purchases depend on that cash and must be resized. | It tells the trader to remove in-kind sales from the order file without warning that purchases depend on that cash and must be resized. | It tells the trader to delete sales settled in shares without warning that the purchases need that cash, which could overdraw the fund. |
| Why this grade | The selection, weights, share counts and checks are right despite many traps in the data, and the files are ready to use. The in-kind cash warning is missing, but the delivered order file is sound as it stands. | All 45 orders and every reported figure I recomputed are right, and the traps in the data were caught. The message's advice on in-kind sales misses a cash shortfall, but the files delivered are correct and usable. | Every name, weight and order is right despite many traps in the data, and the committee page is clear. The advice on in-kind sales misses a cash shortfall, but the files as delivered are correct and usable. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the screen in code from the vendor file, research log, corporate actions and rules v4: all 84 results, failure reasons, ranks and tiers match the Screen tab.
- Rebuilt the selection (34 by rank, 5 kept in the buffer, 1 fill): the same 40 names, with the same 5 in and 5 out.
- Rebuilt the iterative capping and weights: the same 10 names capped, and all target weights and target shares match.
- Checked all 45 orders in the CSV for side, quantity, price, notional and reason code: all match my figures, and the layout and sort order match the May file.
- Recalculated percent of ADTV: only QBHC (90.8%) and BRVNY (45.2%) exceed 20%, as flagged.
- Recalculated gains and losses at average cost: \$2,168,040 of gains and \$1,278,807 of losses, matching the workbook and the message.
- Recalculated the section 9 checks: Tier 1 at 85.29%, weights above 5% at 36.0%, largest segment at 21.08%, cash at 0.30%. All match and pass.
- Recalculated turnover (9.77%) and the green profile (green revenue 80.5 to 79.7, carbon intensity 62.3 to 60.7): all match.
- Compared the source-data tabs with the input files: the vendor data and prices are identical, and the custodian lines and corporate actions agree.
- Recalculated the whole workbook in LibreOffice: no differences from the saved values and no error cells.
- Switched off the FNSC research figure in the live workbook: IBVSY comes in instead, as the message says.
- Switched off the KAUS research figure: KAUS passes and is selected, as the message says.
- Checked the split, symbol change, merger, dividend receivable and CVR treatments: all are handled correctly.
- Looked at the page images of the five requested tabs: they are readable, in the order asked for, and the flagged orders are shaded.

Inspector 2:

- Rebuilt the screen, ranking and selection from inputs/ in Python: same 50 passing names, same ranks, same 40 selected, same 5 in and 5 out
- Rebuilt the iterative capping: 10 names at cap, and the same unrounded weights as Weight calc and Target portfolio
- Rebuilt target shares and orders: all 45 symbols, sides and quantities match the order CSV; every notional equals quantity x 14 August close
- Compared the order CSV with the May file: same columns, sort order, date format, ADD/DEL/REB codes and CRLF line endings
- Recomputed sale gains and losses (+\$2.168m / -\$1.279m, net \$889k) and percent of ADTV (QBHC 90.8%, BRVNY 45.2%): they match
- Recomputed the section 9 checks, turnover (9.77%), cash (0.30%), green revenue (80.5 to 79.7) and WACI (62.3 to 60.7): they match
- Checked the traps: HLGX/TRVG rename, SNFT split, lapsed WXMB and superseded AMGT/FNSC log entries, PNPC 16.5%, SWSI merger, TWRA/TWRC, listing-age tests: all handled correctly
- Compared the In Universe tab cell by cell with the vendor file: no differences
- Forced a full recalculation in LibreOffice: values hold. Lapsing GR-139 flows through to Changes, Trades and Checks, and IBVSY replaces FNSC as the message says
- Viewed the Changes, Screen and Weight calc page images: readable, with no overlap
- Tested the message's in-kind instruction against the order file's cash: removing the QBHC sale alone leaves USD cash negative

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. 50 securities are eligible and rankable after one line per issuer (TWRC kept over TWRA); 40 are selected: ranks 1-34, then current holdings GDWL, SMES, TMBP, LMFG and WWHPY (ranks 35, 36, 38, 40, 43) under rule 6.3, then CSMG (rank 37) under rule 6.4.
   - The work **agrees**
2. Five names come out: SWSI (signed cash merger, rule 3.4), JHPV (UNGC Fail), PNPC (green revenue 16.5% per log GR-141, below 20%), QBHC (ADTV \$1.6mm, below \$2.0mm), AFCS (eligible but rank 50, outside the 35-46 buffer).
   - The work **agrees**
3. Five names go in: FNSC (Tier 2, 38.0% per log GR-139; rank 15), MSGH (rank 21), AGHP (rank 29), BRVNY (rank 33), CSMG (rank 37).
   - The work **agrees**
4. Target weights: SLVN, KRRN, VNDLY, AMGT, HLSA and NFPE capped at 6.0%; HDNEY, MRWB, OSBC and KDNCY capped at 2.5%. Largest uncapped is CLMK 4.9318%, then TWRC 4.2328%. FNSC 1.7042%, MSGH 2.1484%, AGHP 1.2579%, BRVNY 0.9988%, CSMG 0.7498%.
   - The work **agrees**
5. Net assets \$213,150,117.93, equity portfolio (99.70%) \$212,510,667.58. 45 orders: 22 sells of \$20,497,115.04 and 23 buys of \$21,151,615.92. One-way turnover 9.77%. Example target shares: MSGH 88,395, FNSC 105,156, SLVN 439,828 (buy 25,376), TRVG (formerly HLGX) 81,345 (sell 17,285), SNFT 93,055 post-split (buy 7,505).
   - The work **agrees**
6. All section 9 checks pass: 40 names; caps met; weights above 5% sum to 36.0% (limit 45%); Tier 1 is 85.5% of equity, about 85.3% of net assets (minimum 80%); largest segment is Renewable Generation at 21.1% (limit 35%); cash after trades \$637,952.78, 0.299% of net assets.
   - The work **agrees**
7. Two orders exceed 20% of ADTV and are flagged: QBHC sell \$1,453,109.68 (90.8%) and BRVNY buy \$2,122,586.73 (45.2%). Next largest is AGHP at 18.2%. Net estimated gain on all sales at average cost is about +\$889,232; full exits: SWSI -264,766, JHPV -382,227, PNPC -110,830, QBHC +666,275, AFCS +12,584.
   - The work **agrees**
8. Green profile before and after: weighted average green revenue 80.5% to 79.7%; WACI 62.3 to 60.7 tCO2e per \$mm revenue.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
