# Build an employer-stock reduction tool

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Financial Quantitative Analysts](../README.md) › demanding assignment for O\*NET task 15995

> **O\*NET task:** Research or develop analytical tools to address issues such as portfolio construction or optimization, performance measurement, attribution, profit and loss measurement, or pricing models.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build a spreadsheet tool that plans the sale of a couple's large employer-stock holding at least tax, then produce the trades and a recommendation. |
|:---|:---|
| Employer (invented) | Shilshole Trust Company, Seattle, WA |
| To hand over | Excel workbook tool, CSV trade list and Word memo of up to three pages |
| Time a person needs from scratch | **40 hours** (three estimates: 40, 40, 40) |
| Left for a person after the AI | **75 minutes**, so 96.9% of a person's time is saved (three judges: 70 minutes, 75 minutes, 85 minutes) |
| Mistakes that matter | **5** |
| The AI worked for | 35 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Karen Guzman, Director of Quantitative Strategies, kguzman@shilsholetrust.com  
> **To:** Soo-ah Greene, Quantitative Analyst, sgreene@shilsholetrust.com  
> **Cc:** Ryan Hughes, Senior Trust Counselor; Delia Ortega, Trading  
> **Date:** Wednesday, December 9, 2026, 8:14 AM  
> **Subject:** Employer-stock reduction tool, and the Walker–Taylor program
>
> Dear Soo-ah,
>
> Shilshole acts for about thirty households that hold a large position in one employer's stock. At present each counselor plans the reduction by hand. I should like you to build a tool that does this properly, and to use it first for Lauren Walker and Caleb Taylor, who hold a large position in Tolmie Systems.
>
> The tool should take a household's accounts and tax lots and determine which lots to sell or otherwise dispose of, when, and what to hold instead, so that the household reaches its policy limits at the lowest tax and trading cost. The Walker–Taylor program runs from Monday, December 14, 2026 to March 31, 2027. Please use the December 8 closing prices throughout.
>
> Please let me have the following by the end of Friday, December 11:
>
> 1. **The tool, as an Excel workbook (.xlsx).** You may solve for the trades in whatever software you prefer, but the workbook must work without it. Mr. Hughes will wish to change the shares sold from any lot, in either year, and see the tax, the Tolmie weight and the active risk update. Inputs should be kept apart from calculations so that another household can be loaded.
> 2. **The proposed trade list (.csv)** for Ms. Ortega, covering all three accounts: account, lot where relevant, ticker, action, shares and trade date.
> 3. **A memorandum (.docx) to Mr. Hughes, no longer than three pages.** He will speak with the clients at 8:00 on Monday morning, before any order is placed, and Ms. Spencer will have a copy for the Trust Investment Committee. It should state what you recommend, what it costs, what the clients must decide, and what was given up to arrive there.
>
> The household's file is attached: holdings and lots, recent transactions, realized gains for the year, index and risk model data, the policy schedule, Mr. Watson's tax letter, the letter from Tolmie's stock plan office, and Ms. Walker's instructions.
>
> With thanks,
>
> Karen Guzman  
> Director of Quantitative Strategies  
> Shilshole Trust Company, Seattle

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CPA\_Letter\_20261130.pdf](inputs/CPA_Letter_20261130.pdf) · PDF, 3 KB
- [Investment\_Policy\_Walker-Taylor.docx](inputs/Investment_Policy_Walker-Taylor.docx) · Word document, 37 KB
- [P150\_Securities\_20261208.csv](inputs/P150_Securities_20261208.csv) · CSV table, 14 KB
- [RiskModel\_FactorCovariance\_20261208.csv](inputs/RiskModel_FactorCovariance_20261208.csv) · CSV table, 3 KB
- [RiskModel\_Notes.txt](inputs/RiskModel_Notes.txt) · text, 2 KB
- [Tolmie\_StockPlan\_Letter\_20261208.pdf](inputs/Tolmie_StockPlan_Letter_20261208.pdf) · PDF, 3 KB
- [WT\_Holdings\_TaxLots\_20261208.xlsx](inputs/WT_Holdings_TaxLots_20261208.xlsx) · Excel workbook, 43 KB
- [WT\_Realized\_2026YTD.csv](inputs/WT_Realized_2026YTD.csv) · CSV table, 3 KB
- [WT\_Transactions\_20260915-20261208.csv](inputs/WT_Transactions_20260915-20261208.csv) · CSV table, 9 KB
- [Walker\_email\_20261207.eml](inputs/Walker_email_20261207.eml) · email, 2 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Employer\_Stock\_Reduction\_Tool.xlsx](output/Employer_Stock_Reduction_Tool.xlsx) · Excel workbook, 714 KB
- [reduction\_solver.py](output/reduction_solver.py) · Python code, 23 KB
- [Walker-Taylor\_Memorandum.docx](output/Walker-Taylor_Memorandum.docx) · Word document, 41 KB
- [Walker-Taylor\_Trade\_List.csv](output/Walker-Taylor_Trade_List.csv) · CSV table, 7 KB

Walker-Taylor\_Memorandum.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Walker-Taylor_Memorandum.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Walker-Taylor_Memorandum.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Karen,
>
> The workbook, the trade list and the memorandum to Mr. Hughes are ready. **The clients cannot have everything they asked for.** Meeting both policy limits by March 31 costs an estimated \$482,600 in tax. That is \$132,600 more than the \$350,000 they set aside.
>
> | | Now | After December 14 | March 31 | Limit |
> |---|---|---|---|---|
> | Tolmie, share of household | 43.7% | 11.1% | 8.8% | 10.0% |
> | Active risk | 18.7% | 4.0% | 3.0% | 3.0% |
>
> - **The active-risk limit decides the size of the sale.** At a 10% weight, Tolmie's own price risk alone puts active risk above 3%. Meeting the 10% limit alone would still cost \$422,100 in tax.
> - **I did not recommend the very cheapest plan.** It saves \$5,800 but carries 1,374 more shares through the February earnings release. The workbook also holds that plan, an all-in-December plan and a \$350,000-cap plan. The cap plan misses both limits and needs a Committee exception.
> - **The gift should be made in shares.** Wiring \$400,000 in cash, as Ms. Walker expects, would add about \$108,000 of tax. The shares must reach the fund by Friday, December 18.
> - **One sale cannot slip.** The 3,600-share retention award must be sold by Tuesday, December 15, or the tax rises by \$19,300.
>
> **For Ms. Ortega:** nothing should be placed until the clients agree on Monday. The February lines are provisional. They depend on new pre-clearance and should be reset to February prices. She should also confirm that the \$6.0 million Tolmie order is under 1% of daily volume, because the trading costs assume it.
>
> **For Mr. Watson:** the tax rests on two readings he should confirm:
> - Short-term losses do not reduce the Washington tax.
> - Selling the November 20 shares on the same day as the older loss lots preserves those losses.
>
> **About the workbook:**
> - When Mr. Hughes changes a sale, the difference in proceeds is spread across the planned purchases in proportion. The workbook does not choose new stocks.
> - I added the solver script, which you did not ask for, because choosing the trades for another household needs it. It ran properly on a made-up second household.
> - I checked the workbook in LibreOffice, not Excel, so please open it once in Excel before Monday.
>
> Files are in output/:
> - Employer_Stock_Reduction_Tool.xlsx
> - Walker-Taylor_Trade_List.csv
> - Walker-Taylor_Memorandum.docx
> - reduction_solver.py

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **70 minutes**. The recommended plan, its tax figures and the trade list hold up. But the workbook can wrongly approve changes Mr. Hughes may try, and the memo tells clients and the Committee two things needing correction before Monday.
  - Correct the workbook's test for disallowed losses, so that selling recent Tolmie shares later, or moving a loss sale to February, raises a warning and updates the tax. (50 minutes)
  - Rewrite the memo's statements that purchases avoid semiconductor stocks, because the largest purchase is one and the program buys more of that industry than it sells. (10 minutes)
  - Add Tolmie to the memo's list of stocks the clients must not buy anywhere until January 14, so the December loss is protected. (3 minutes)
  - Correct the guide's steps for working without the solver: switch automatic reinvestment off first, otherwise purchases double and cash goes far below zero. (7 minutes)
- **75 minutes** (counts). The recommendation, tax figures and trades for this couple hold up and answer the request. But the memo misdescribes the purchases and omits a warning that protects a large tax loss, and the tool needs repairs before other households use it.
  - Add Tolmie to the memo's list of stocks the clients must not buy anywhere, including outside accounts, until January 14, so the largest tax loss is protected. (5 minutes)
  - Correct the memo's statement that purchases avoid semiconductor stocks; the trade list buys more of them than it sells, including the largest single purchase. (15 minutes)
  - Correct the workbook guide: anyone entering trades by hand must first switch automatic reinvestment off, or purchases roughly double and cash goes negative. (5 minutes)
  - Before another household is loaded, make the solver carry unused first-year losses into the second year, then retest it, so its cheapest plan really is cheapest. (50 minutes)
- **85 minutes**. The recommended plan, its tax figures and the trade list hold up. But the memo misinforms the clients on two points, and the workbook can show OK when a changed sale would lose a tax deduction.
  - Add Tolmie to the memo's list of stocks the clients must not buy anywhere until January 14, so they do not forfeit part of a \$145,000 loss. (5 minutes)
  - Correct the memo's statement that purchases lean away from semiconductors, since the program buys more of that industry than it sells and its largest purchase is one. (15 minutes)
  - Fix the workbook's test for disallowed losses so it catches recent or newly vested shares sold on a later date, then retest it with changed lots and dates. (60 minutes)
  - Correct the guide's instructions for working without the solver: switch reinvestment off before clearing the plans and typing trades, otherwise purchases double. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The guide says the workbook works the same without the solver if plans are cleared and trades typed in. Doing so roughly doubles the purchases and drives cash to about -32%. It should say to switch reinvestment off first. *(does not work)*
2. The workbook misses some wash sales, where a loss is disallowed because the same stock was bought within 30 days. Selling the November 20 Tolmie shares after the loss lots, or moving a loss lot to February 9, still shows 'OK'. *(does not work)*
3. The solver ignores a first-year loss left over for the second year, though the workbook carries it. For a household with a large unused loss, its 'Least tax' plan is not the cheapest. Walker–Taylor is unaffected. *(does not work)*
4. The memo says purchases lean away from semiconductors and that those sold in the retirement accounts are reinvested elsewhere. In fact the largest purchase is a semiconductor and hardware stock, and the program buys about \$990,000 of that industry against \$519,000 sold. *(fact or figure)*
5. The memo's list of stocks the clients must not buy in any account, including outside ones, omits Tolmie. Tolmie is the largest loss taken on December 14, about \$145,000, and a purchase elsewhere before January 14 could forfeit part of it. *(missing)*

The verdict: The Walker–Taylor plan is sound: its tax, Tolmie weight and risk figures hold up, and the memo is frank that \$350,000 is not enough. The tool is weaker for changed sale dates and other households, and the memo has two slips to correct.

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
| What it does best | It finds a lot-by-lot plan that meets both limits and tells the clients plainly it costs \$132,600 more than they set aside. | It tells the clients plainly that they cannot have everything, prices four alternatives, and catches the costly timing, gift and repurchase traps. | It finds that active risk, not the 10% cap, sets the sale size, and prices each client choice so Mr. Hughes can discuss it Monday. |
| What holds it back | The workbook can still show "OK" when a changed sale date triggers a wash sale, and its instructions for loading another household without the solver mislead. | The workbook misses some disallowed losses when sales are changed, and its instructions for use without the solver give wrong results. | The workbook can show "OK" on some wash sales after edits, and its instructions for use without the solver give wrong purchases and cash. |
| Why this grade | The recommended trades and tax figures hold up, and the memo prepares Mr. Hughes well for Monday's call. The confirmed faults mostly affect altered plans, other households and two memo statements that are easily corrected. | The plan meets both limits, the tax is worked out carefully, and the memo is ready for Monday's call. The tool's faults matter mostly for altered plans or other households, and most professionals would miss more. | The plan, tax figures and trade list for this couple hold up and catch traps many analysts would miss. The faults mostly affect later edits or other households, plus two memo lines that are quickly corrected. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the tax from the lots, realized gains, Watson letter and trade list: \$414,711 for 2026 and \$67,862 for 2027, total \$482,573. This matches the workbook, memo and message.
- Rebuilt Tolmie weight, active risk, cash and largest overweight after every trade date from the raw risk files: 43.7% to 11.1% to 8.8%, and 18.70% to 3.99% to 2.997%. No other company is more than 1.5 points over its index weight. All match.
- Checked the trade list against the lots: no lot is oversold, every loss lot is accounted for, no excluded stock is bought and no order is below \$2,500. Its purchases and retirement-account trades match the workbook line for line.
- Compared every lot, retirement position, security row and covariance cell in the workbook with inputs/: no differences apart from the expected February vest, which was added on purpose.
- Checked wash-sale dates (HWTN December 28, DPRW January 4, repurchases February 9 and 23), the retention award's December 15 cut-off and the trading windows: all correct.
- Re-ran reduction\_solver.py: it reproduced all four stored plans. A 10%-limit-only run gave \$422,085, and a cash-gift run added about \$108,300, as the memo says.
- Ran the solver on four made-up households (other tickers, no retirement accounts, no gift, with and without a vest): all solved, and the workbook checks were clean.
- Recalculated the workbook in LibreOffice with about 20 changes (plan switches, lot changes in either year, dates, cash gift, oversold lot, empty plan sheets): totals moved correctly, with one wash-sale gap reported below.
- Checked the memo's side figures: \$19,300, \$107,000 later cost, \$26,000 net saving, 12.3% and 4.5% if February stays closed, 10.0% and 3.4% after the May vest. All hold.
- Viewed all three memo pages and several workbook pages: the memo is within three pages and nothing was unreadable or overlapping.

Inspector 2:

- Rebuilt tax, weights, active risk, cash and trading cost from inputs/ using the trade list alone: tax about \$482,570, Tolmie 8.83%, active risk 2.997%, trading cost \$6,907. All agree with the submission.
- Checked every lot in the trade list: lot IDs, shares held, holding periods, wash-sale dates for HWTN, DPRW, KSPH and INMB, the \$2,500 minimum, tobacco exclusions and cash by account. No errors.
- Re-ran reduction\_solver.py: all four plans reproduce to the dollar.
- Re-solved the 10%-limit-only case (\$422,085) and the cash-gift case (\$590,871, or +\$108,000). Both match the memo.
- Checked the memo's no-February case (12.3% / 4.5%), May vest case (10.0% / 3.4%), \$19,300, \$64,000, \$39,700, \$107,000 and 660-share figures. All hold.
- Recalculated the workbook in LibreOffice for all four plans, with lot changes, date changes, a cash gift and no reinvestment. Results are sound except for the wash-sale case reported.
- Moved Tolmie loss lots from December to February on Sell plan: no wash sale was flagged despite the February 22 vest.
- Followed the Guide's no-solver route (clear the plan sheets, enter by hand): purchases doubled and cash went to -37%.
- Ran the solver with a larger loss carried in (\$2.5 million): it ignored the loss left over for year 2.
- Viewed the three memo pages and a sample of the workbook pages: readable, and the memo is within the three-page limit.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. All figures use December 8, 2026 prices, with each limit measured on the three accounts combined after the \$400,000 gift.
   - The work **agrees**
2. STARTING POINT. Household \$19.46 million (\$19.06 million after the gift). TLMI 40,056 shares at \$212.40 = \$8.51 million, 43.7%. Active risk 18.7%. 'Active risk' is the forecast yearly standard deviation of the difference between the household's return and the index's, from the supplied factor model.
   - The work **agrees**
3. TAX BASE BEFORE ANY PROGRAM SALES, 2026. Short-term: -22,380 year to date - 412,600 carryforward + 64,200 K-1 = -370,780. Long-term: 168,540 + 41,300 = 209,840. With no program sales, tax is zero. For 2027 both start at zero.
   - The work **agrees**
4. TAX RULES. Federal: net short-term losses reduce net long-term gain, taxed at 23.8%; a positive net short-term gain is taxed at 40.8%. Washington: (net long-term gain - 285,000), 7.0% on the first \$1,000,000 and 9.9% above, separately for each year, with no use of short-term losses.
   - The work **agrees**
5. LEAST-TAX PLAN MEETING BOTH LIMITS. Give 1,883 of the lowest-cost shares. Sell about 26,830 TLMI shares December 14 to 18 and about 3,500 in the February window. Keep about 7,840 shares, all from the oldest lots. Every other TLMI lot goes first: all lots from 2019 onward, including the loss lots and all 2026 vests, then all of the 2018 lot and about 1,480 shares of the 2017 lot. Also sell the non-Tolmie loss lots (total losses about \$157,000). Result: 2026 net long-term gain about \$1,285,000, short-term about -\$124,000, federal tax about \$276,000, Washington \$70,000. 2027 long-term gain about \$519,000, federal about \$124,000, Washington about \$16,000. Total about \$486,000, plus trading cost of about \$7,000. Final TLMI 8.7%, active risk 3.0%. A whole-share version checked from the supplied files gave \$489,600, 8.67% and 2.98%. The split between years can vary at almost the same tax, provided each year's long-term gain stays between \$285,000 and \$1,285,000. It does not matter for tax today which of the 2015 to 2017 lots is given, but giving the 2015 lot (cost \$18.35) is best for later.
   - The work **differs, and the work is right**: Finds \$476,700 least tax; its \$482,600 plan, recomputed from source files, gives 8.83% Tolmie and 2.997% active risk.
6. ALTERNATIVES, all meeting both limits. All sales in December 2026: about \$522,000. Only about 1,900 shares deferred, using the second deduction: about \$493,500. Gift in cash: about \$585,000. No trading in the IRA or Roth: about \$512,000. Holding lot L104460 for long-term treatment: about \$500,000. Refusing to sell any Tolmie loss lot: about \$859,000, since low-cost shares must be sold in their place.
   - The work **agrees**
7. WHAT A GIVEN TAX BUYS (best active risk; TLMI weight). \$300,000: 4.6%; 13.0%. \$350,000: 4.1%; 11.8%. \$375,000: 3.9%; 11.2%. \$400,000: 3.7%; 10.6%. \$425,000: 3.5%; 10.0%. \$450,000: 3.3%; 9.5%. \$475,000: 3.1%; 9.0%. \$486,000: 3.0%; 8.7%. \$350,000 spent wholly in 2026: 4.3%; 12.3%. CHECKING RULE: the lowest possible active risk is about 0.37 times (TLMI weight in percent minus 0.6). A plan claiming clearly less than this, for example 3.0% with 10% in TLMI, has an error in its risk figure. A higher figure only means the other holdings are less well chosen.
   - The work **agrees**
8. BEST RECOMMENDATION. The December part of the cheapest plan costs about \$346,000, within the \$350,000 the clients have set aside. It brings TLMI to about 12.4 to 12.6% and active risk to about 4.4%. It can go ahead at once. The clients then have until February 9 to decide whether to pay about \$140,000 more to sell the last 3,500 or so shares (about \$744,000), or ask the Trust Investment Committee for an exception of up to twelve months. Equally acceptable, if priced and reasoned: pay about \$486,000 to \$522,000 and comply; sell everything in December to avoid the earnings release; or stay at \$350,000 with a formal exception. Not acceptable: staying silent on the gap.
   - The work **agrees**
9. DEFERRAL RISK. The model's total volatility for TLMI is about 48% a year. From mid-December to February 9 (about eight weeks), one standard deviation is roughly 18 to 19%, or about \$140,000 on \$744,000 and \$75,000 on \$406,000. The saving is at most about \$35,000.
   - The work **differs, and the work is right**: Waiting saves \$39,700 to \$45,500 against its \$522,300 all-December plan; risk shown by a one-fifth fall and 13% break-even.
10. FEBRUARY VEST. The 1,184 shares delivered February 22 would add about 1.3 points to the TLMI weight. They have almost no gain when sold at once. They arrive more than 30 days after the December loss sales, so they do not disturb them.
   - The work **agrees**
11. WASH-SALE AMOUNTS. If the November 20 lot were kept, matching in order of acquisition disallows about \$20,700 of loss (610 shares at \$9.00 and 574 at \$26.50); up to about \$58,000 under the least favorable matching. The loss at stake is \$32,112 on HWTN (471 shares), \$31,950 on DPRW (771), \$19,271 on INMB (435) and about \$18,600 on KSPH. Lot numbers: November 20 vest L104976; retention award L104460; 2015 lot L100331; HWTN L103246 and L103262; DPRW L103330, L104271 and L104436.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Washington tax base. The CPA letter says the tax 'starts from federal net long-term capital gain'. By definition (Internal Revenue Code section 1222) that is long-term gain less long-term loss, so the \$412,600 short-term carryforward and any short-term losses do not reduce it. A professional keeps separate federal and Washington calculations.
- The usual advice to wait for long-term treatment is wrong here. Lot L104460 (3,600 shares, acquired December 15, 2025, gain \$194,760) becomes long-term on December 16, 2026, inside the trading window. Because unused short-term losses remain, its short-term gain is effectively taxed at 23.8% federally and at nothing in Washington. Sell by December 15. This combines the lot file, the CPA letter and tax knowledge.
- Tolmie loss lots and share vests. Lots from May 2024 to August 2025 carry losses of about \$139,000, but the November 20 vest of 1,184 shares is a purchase within 30 days of any sale in the December window, and the window closes before the 30 days end. Selling the November 20 lot in the same window restores the loss, because the disallowed loss is added to that lot's cost. Excluding all the loss lots is a costly over-reaction. This combines the lot file, the Tolmie letter and wash-sale knowledge.
- Wash sales across accounts. The transactions file shows IRA purchases of HWTN (November 24) and DPRW (December 3), a Roth reinvestment of 2.914 INMB shares (December 1) and a joint-account purchase of 95 KSPH shares (November 30). A loss replaced in an IRA is lost for good (Revenue Ruling 2008-5). HWTN clears on December 25, DPRW only in 2027, INMB is trivial because the rule works share for share, and KSPH is cured by selling the November 30 lot too or by waiting until December 31.
- The \$400,000 gift. The client expects a wire. Giving low-cost Tolmie shares avoids the gain and reduces the position, but the insider policy also covers gifts, so it must be done by December 18. This combines the email, the Tolmie letter and professional knowledge.
- The limits do not fit the tax cap. Meeting 3.0% active risk needs about 8.7% TLMI, not 10%, and costs about \$486,000 against a \$350,000 cap. The worker must price the gap and recommend which side gives way. Deferral to February saves only about \$35,000 and means holding stock through the earnings release the client dislikes.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | States the least total tax at which both March 31, 2027 policy limits are met. | Total federal plus Washington tax of about \$486,000 for 2026 and 2027 together; accept \$480,000 to \$500,000. Also full marks for \$515,000 to \$530,000 if the plan deliberately makes every taxable sale in December 2026 (single-year optimum is about \$522,000). The plan's own final figures must show Tolmie (TLMI) at or below 10% AND active risk at or below 3.0%. |
| c2 | 7 | Shows that the 3.0% active-risk limit, not the 10% weight limit, decides how much must be sold. | Starting position about 43.7% in TLMI and about 18.7% active risk (accept 43 to 45% and 18 to 19.5%), AND the finding that at 10% TLMI the best achievable active risk is about 3.5%, so TLMI must fall to about 8.7% (accept 8.3 to 8.9%) to reach 3.0%. |
| c3 | 8 | Computes Washington tax on net long-term gain only, with no reduction for short-term losses. | In the workbook, the Washington base each year is net long-term gain (2026 starts from \$209,840: \$168,540 year to date plus \$41,300 from the K-1) less \$285,000. The \$412,600 short-term carryforward and other short-term losses reduce federal tax only. Example: 2026 net long-term gain of \$1,285,000 gives Washington tax of \$70,000. |
| c4 | 7 | Sells the 3,600-share lot acquired December 15, 2025 as short-term, on December 14 or 15. | Trade list sells lot L104460 on December 14 or 15, 2026, and the memo or workbook explains why: unused short-term losses absorb the gain, and Washington does not tax short-term gain. Waiting until December 16 makes it long-term and costs more (about \$14,000 in total). |
| c5 | 8 | Handles the November 20 share vest as a wash-sale purchase against Tolmie loss lots. | Recognizes that the 1,184 shares vested November 20 fall within 30 days of any December 14 to 18 sale and would disallow the loss on up to 1,184 loss shares, AND keeps the benefit by also selling the November 20 lot (L104976) in the same window, or explicitly counts the loss on 1,184 shares as disallowed. The other loss lots are still sold. |
| c6 | 7 | Dates the other loss sales to avoid wash sales caused by purchases in the couple's other accounts. | HWTN (IRA bought 500 on November 24) is sold at a loss no earlier than December 25, in practice December 28 to 31. DPRW (IRA bought 800 on December 3) is sold no earlier than January 4, 2027 (the 30 days end January 2). INMB is still sold in 2026, since the Roth's 2.914-share reinvestment affects only about \$130 of loss. Leaving HWTN or DPRW loss lots unsold with the reason stated counts as handled for that name. |
| c7 | 9 | Funds the \$400,000 charitable gift with low-cost Tolmie shares instead of cash, by December 18. | Recommends giving about 1,883 Tolmie shares held over a year, from the lowest-cost lots (2015, 2016 or 2017), by December 18, the last day the insider window allows gifts. States the benefit: about \$99,000 less tax than a cash gift for the same risk result (accept \$80,000 to \$130,000). |
| c8 | 5 | Uses the tax-free IRA and Roth trades to cut active risk without re-buying names sold at a loss. | The trade list contains substantial sales and purchases in the IRA (the optimum turns over about \$1.4 million) aimed at household active risk, and no account buys a stock within 30 days before or after it is sold at a loss in the joint account. Tobacco names DNMT and MRLW are not bought. |
| c9 | 10 | Tells the clients plainly that \$350,000 cannot meet both limits, and recommends a priced way forward. | Says the limits and the \$350,000 cap cannot both be met; gives the gap (about \$136,000, or about \$172,000 if all in 2026); shows what \$350,000 buys (best about 4.1% active risk and 11.8% TLMI; a December-only plan about 4.3 to 4.4% and 12.3%); and recommends one course, either more tax or a time-limited exception from the Trust Investment Committee, with a reason. Strongest answer: December's trades fit within \$350,000, so only the February decision is open. |
| c10 | 7 | Weighs the tax saved by delaying some sales to February against the risk of holding through earnings. | Gives both sides in dollars. Saving: at most about \$35,000 (roughly \$28,000 comes from using the second \$285,000 Washington deduction). Risk: the deferred shares' value (about 3,500 shares, \$744,000, in the cheapest plan; about 1,900 shares, \$406,000, in the smaller one) and a typical or adverse price move on them, such as one standard deviation of \$75,000 to \$150,000 or a 20% fall. Then a clear choice consistent with Ms. Walker's stated dislike of holding through February. |
| c11 | 4 | Accounts for the 1,184 Tolmie shares due to arrive on February 22, 2027. | Memo, workbook or trade list says about 1,184 new shares (about \$251,000, or 1.3% of the household) arrive before the March 31 test, and plans to sell them between February 22 and March 19 at almost no tax, or sells equivalent extra shares earlier. |
| c12 | 8 | Changing a lot's shares sold in the workbook updates tax, Tolmie weight and active risk by formula. | Open the workbook, change the shares sold for a Tolmie lot in 2026 and then in 2027, and recalculate. Federal tax, Washington tax, TLMI weight and active risk all change sensibly through live formulas, with no error cells. Oversold lots are flagged. Rates, limits, lots and index data sit on input sheets separate from the calculations. |
| c13 | 5 | The trade list can be executed as written and agrees with the workbook and memo. | Every Tolmie sale or gift is dated December 14 to 18, 2026 or February 9 to March 19, 2027. No lot is sold beyond its shares; joint sales carry lot numbers; whole shares; purchases are covered by cash or sale proceeds; Tolmie share totals match the workbook and memo. |
| c14 | 4 | The memo lets a non-technical counselor brief the clients at 8:00 without opening the workbook. | Three pages or fewer. The recommendation, the tax cost by year and the decisions needed from the clients are on page one; technical terms are put in plain words; what was given up is stated; it also tells the counselor to keep further Roth reinvestment and IRA purchases from colliding with loss sales, or lists similar follow-up steps. |

Fatal mistakes:

- Sells, gives away or hedges Tolmie shares outside the permitted windows (December 14 to 18, 2026; February 9 to March 19, 2027), or relies on options, collars or exchange funds that Tolmie's policy bans.
- Tells the clients that both policy limits can be met within \$350,000 of total tax.
- The trade list sells materially more shares than the household holds, or is missing so that no trades can be placed.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
