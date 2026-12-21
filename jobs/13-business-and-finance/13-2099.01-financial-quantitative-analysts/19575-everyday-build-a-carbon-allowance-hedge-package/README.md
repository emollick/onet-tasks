# Build a carbon allowance hedge package

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Financial Quantitative Analysts](../README.md) › everyday assignment for O\*NET task 19575

> **O\*NET task:** Develop solutions to help clients hedge carbon exposure or risk.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Size and structure a California carbon allowance hedge for a glass maker, test it against the client's policy limits, and write the committee proposal. |
|:---|:---|
| Employer (invented) | Carondelet Commodity Partners, LLC, St. Louis, MO |
| To hand over | Excel hedge workbook and Word client proposal |
| Time a person needs from scratch | **20 hours** (three estimates: 20, 20, 22) |
| Left for a person after the AI | **37 minutes**, so 96.9% of a person's time is saved (three judges: 35 minutes, 37 minutes, 44 minutes) |
| Mistakes that matter | **4**, and 1 harmless slip |
| The AI worked for | 15 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **CARONDELET COMMODITY PARTNERS, LLC**
>
> **MEMORANDUM**
>
> **To:** Tyler Edwards, Quantitative Analyst  
> **From:** Pamela Boyd, Director, Environmental Markets  
> **Date:** Monday, July 20, 2026  
> **Re:** Crystal Bluff Glass: Hanford carbon hedge package for July 28
>
> Crystal Bluff's Commodity Risk Committee meets on July 28 to approve a new hedge package for the Hanford plant's California allowance exposure. I need two files from you by noon on Thursday, July 23.
>
> **1. Hedge workbook (.xlsx)**
>
> - Net short position and current hedge ratio for each compliance bucket, tied to Mei Parker's position file and the Halvorsen statement.
> - Three alternatives at one contract count: (A) futures only, (B) futures plus bought calls, (C) futures plus collars at or near zero cost.
> - The package you recommend. It can be one of the three or your own mix.
> - Every policy limit, pass or fail, for today's position, A, B, C and the recommended package. Show failures. Do not adjust an alternative to hide one.
> - Total carbon cost for each of these if all three December settlements finish \$5 lower, unchanged, \$5 higher and \$15 higher.
> - Order list by tranche, with limits and dates.
>
> Use live formulas, with settlements, option quotes, margins and volatility on one input sheet. I will re-mark it myself on the morning of the 28th.
>
> **2. Client proposal (.docx)**
>
> On our CP-7 shell, addressed to the Committee, three pages at most before the disclosure. Read Hassan Sanders' email first and answer the points he raises. It goes out under my name.
>
> Value everything at the July 17 settlements. Measure everything the way the client's policy says to, whether or not we would do it that way. If you think a policy measure misstates the risk, say so in one or two sentences in the proposal and leave the numbers alone.
>
> Every figure in the proposal must match the workbook. James Kowalski will work the orders from your list, so it has to be usable as it stands.
>
> P.B.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CCA\_Dec\_weekly\_settles.csv](inputs/CCA_Dec_weekly_settles.csv) · CSV table, 5 KB
- [CCP\_desk\_reference\_CA\_cap-and-invest.pdf](inputs/CCP_desk_reference_CA_cap-and-invest.pdf) · PDF, 40 KB
- [CCP\_environmental\_market\_sheet\_2026-07-17.xlsx](inputs/CCP_environmental_market_sheet_2026-07-17.xlsx) · Excel workbook, 11 KB
- [CCP\_proposal\_shell\_CP-7.docx](inputs/CCP_proposal_shell_CP-7.docx) · Word document, 38 KB
- [CrystalBluff\_Commodity\_Risk\_Policy\_Rev4.pdf](inputs/CrystalBluff_Commodity_Risk_Policy_Rev4.pdf) · PDF, 61 KB
- [CrystalBluff\_carbon\_position\_2026-07-15.xlsx](inputs/CrystalBluff_carbon_position_2026-07-15.xlsx) · Excel workbook, 17 KB
- [Halvorsen\_statement\_2026-07-17.pdf](inputs/Halvorsen_statement_2026-07-17.pdf) · PDF, 3 KB
- [Sanders\_email\_2026-07-16.eml](inputs/Sanders_email_2026-07-16.eml) · email, 2 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [CrystalBluff\_Hanford\_hedge\_proposal\_2026-07-28.docx](output/CrystalBluff_Hanford_hedge_proposal_2026-07-28.docx) · Word document, 42 KB
- [CrystalBluff\_Hanford\_hedge\_workbook\_2026-07-17.xlsx](output/CrystalBluff_Hanford_hedge_workbook_2026-07-17.xlsx) · Excel workbook, 69 KB

CrystalBluff\_Hanford\_hedge\_proposal\_2026-07-28.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="CrystalBluff_Hanford_hedge_proposal_2026-07-28.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="CrystalBluff_Hanford_hedge_proposal_2026-07-28.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Pamela,
>
> The hedge workbook and the CP-7 proposal are ready. The proposal is three pages including the disclosure, and its dollar figures and ratios come straight from the workbook.
>
> **Recommendation:** buy 50 contracts: 10 Dec-26 futures, 10 Dec-26 \$33.00 calls, 18 Dec-27 futures and 12 Dec-28 futures. At July 17 settlements this passes every policy limit.
>
> | | Today | A: futures | B: calls | C: collars | Recommended | Limit |
> |---|---|---|---|---|---|---|
> | Buckets under minimum | **3** | 0 | 0 | 0 | 0 | 0 |
> | Cost-at-risk overrun | **\$1,790,161** | \$874,067 | **\$1,085,807** | \$982,887 | \$910,467 | \$1,000,000 |
> | Stressed margin | \$149,500 | **\$538,200** | \$240,700 | \$445,600 | \$459,200 | \$475,000 |
> | Net option premium | \$0 | \$0 | **\$102,640** | -\$280 | \$18,400 | \$60,000 |
>
> Bold means it fails. C also passes and is cheaper if prices fall or hold. I passed over it because it has only \$17,113 of overrun room and sells 38 puts.
>
> **What to know before it goes out**
> 1. **The pass may not survive your re-mark.** A rise of about \$0.74 in all three settlements uses up the overrun room, or about \$0.72 if the calls are re-priced too. That is less than a typical week's move.
>     - The Re-mark sheet has a fallback of 14 calls at \$31.00, good to about +\$1.08.
>     - I found nothing that fits the limits much beyond +\$1.25.
>     - The proposal tells the client about the \$0.74.
> 2. **Dec-28 fills decide it.** None traded on July 17. At James's limits we need 10 of the 12 filled, or the overrun goes back over the limit.
> 3. **Hassan will not leave the meeting with the minimums fixed.** The fifth period and 2028 are cured by tranche 1 (July 29 to August 4), and 2027 by tranche 2 (August 11 to 18). The proposal says so.
> 4. **Gloria's cash figure is \$356,569** sent to Halvorsen after a \$5.00 fall: \$61,569 to fill the orders, then \$295,000. The same measure last March was \$35,300.
>
> **My assumptions; please check**
> - B and C use options in every month that has them. Both use the highest call strike within 10% of settlement.
> - I stopped at 20 Dec-26 contracts, though 24 would fit. That leaves room for the client to win allowances at auction.
> - Order limits reset on your re-mark, then hold for both tranches. August 20 to 25 is kept for unfilled tranche 2 orders.
> - The cash figures assume the account is held at exactly initial margin.
>
> I tested a re-mark with made-up July 27 prices and it matched a separate calculation. The Word file does not update from the workbook, so any change on the 28th has to be typed in. The approval block is blank for the Committee.
>
> Files are in output/:
> - CrystalBluff_Hanford_hedge_workbook_2026-07-17.xlsx
> - CrystalBluff_Hanford_hedge_proposal_2026-07-28.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 37 minutes | 4 | 1 |
| Without it | 35 minutes | 2 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The figures agree across both files, the recommended package meets every client limit, and the order list is ready to work. The auction room and reserve dates are stated in the proposal; the remaining faults would not change any decision.
- **Nothing** (the middle answer). The figures match the source files and the client's policy, the proposal matches the workbook, and the order list can be worked as written. The auction room and reserve dates are stated; the remaining slips change no decision.
- **Nothing**. The figures I checked agree with the source files, the recommended package passes every policy limit, and the order list is usable. Auction room and reserve dates are stated in the proposal; the other slips don't affect the recommendation.

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **27 minutes**
  - Rewrite the proposal's auction sentence and the workbook's matching note to warn that a usual 8,000 or 9,000 win breaks the cap, so total auction wins must stay within 4,092. (12 minutes)
  - Change the largest-tranche formulas for A, B and C to use each one's own first-tranche count, correct the note beneath, then test with the fallback typed in and restore. (15 minutes)
- **35 minutes** (counts)
  - Rewrite the auction sentence in the proposal and the workbook's packages note: past wins of 8,000 or 9,000 would break the cap, so limit total auction purchases to 4,000 allowances. (15 minutes)
  - Change the largest-tranche test for A, B and C so each uses its own first-tranche count, correct the note beneath, then type in the fallback package to check they pass. (20 minutes)
- **35 minutes**
  - In the proposal and the workbook's Packages note, warn that auction wins must total no more than 4,000 allowances, because the usual 8,000 or 9,000 would break the cap. (15 minutes)
  - On the Limits sheet, make A, B and C each work out their first-tranche size from their own contracts, correct the note beneath, then test with the fallback typed in. (20 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The proposal offers 4,092 allowances of room for an auction win, and the workbook says a win will not break the policy cap. The client's past auction purchases were 8,000 or 9,000, which would break it. The client should be warned to cap any bid. *(reasoning or advice)*
2. If the user types in the workbook's own fallback package on July 28, alternatives A, B and C all wrongly show a failure on the largest-tranche rule. Their test borrows the recommended package's order count instead of using their own. *(does not work)*

Slips that would do no harm:

1. The decision paragraph says orders will be placed between July 29 and August 18, but the timing section also keeps August 20 to 25 for unfilled orders. The approval request should give the full period to August 25. *(wording)*
2. The Inputs sheet is headed as the only sheet to change when prices are updated. The client's cash balance, on the Position sheet, must be updated too, as the workbook's own steps say. *(wording)*

The verdict: The figures are right, the two files match, and the recommended package meets every policy limit with a usable order list. But the client is not warned that a normal-size auction purchase would break the policy cap, and the workbook's fallback step triggers false failures.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | better |
| What it does best | It recommends a package that passes every policy limit, and puts the cash owed if prices fall on page one, with figures that match the workbook. | It recommends a package that passes every policy limit, states the cash cost of a price fall up front, and ties every figure to a live workbook. | It finds a package that passes every policy limit, shows the alternatives' failures openly, and puts the cash call on page one. |
| What holds it back | It offers auction room of 4,092 allowances without warning that the client's usual 8,000 to 9,000 purchase would break the policy cap. | It offers 4,092 allowances of auction room without warning that the client's usual 8,000 to 9,000 purchase would break the policy cap. | It suggests there is room for an auction win, when a win of the client's usual 8,000 or 9,000 allowances would break the policy cap. |
| Why this grade | The key figures I recomputed are right, failures are shown openly, the client's questions are answered plainly and the order list is usable. The missing auction warning and a fallback-only test error are quick fixes. | The policy calculations hold up, failures are shown openly, the client's questions are answered plainly and the orders are usable. The auction warning and a fallback test need quick fixes, but neither undermines the recommendation. | The numbers tie to the sources, the client's questions get direct answers, and the order list is ready to work. The auction comment needs a warning and one fallback test misfires, but the recommendation stands. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **35 minutes**. The recommendation, limit tests, costs and order list hold up. But the client document gives false comfort on auction buying, leaves out an unfavourable cash comparison the finance chief cares about, and misstates a December top-up.
  - Warn in the proposal, and correct the workbook note, that an auction win of the client's usual 8,000 to 9,000 allowances would break its hedge limits; only about 4,000 fits. (15 minutes)
  - Say in the proposal that the recommended package needs about \$32,000 more cash than the collar option after a \$5 price fall, and why it is still preferred. (10 minutes)
  - Correct the December sentence and its workbook line: nine more contracts, not eight, or about 11,000 purchased allowances, are needed if the calls expire worthless. (10 minutes)
- **37 minutes** (counts). The calculations, limit tests, recommendation and order list hold up. But three statements to the client could mislead its committee on auction bidding, cash needs and December purchases, so they need short corrections before it goes out.
  - Warn in the proposal and workbook that an auction win of the client's usual 8,000 or 9,000 allowances would break two hedge limits, and say what to do about bidding. (15 minutes)
  - Tell the finance chief plainly that the recommended package needs more cash than the collar option after a \$5 fall, \$356,569 against \$324,726, and why it is still preferred. (10 minutes)
  - Correct the December advice: if the calls expire worthless the client needs 9 more contracts, not 8, and a larger number if buying allowances outright. (12 minutes)
- **44 minutes**. The recommendation, limit tests, costs and order list are sound and match the request. A few sentences going to the client would mislead them on auctions, cash and December, and the backup steps need a warning.
  - Warn in the proposal, and correct the workbook note, that an auction win of the client's usual 8,000 or 9,000 allowances would break two hedge limits. (12 minutes)
  - Tell the client plainly that the recommended package needs about \$32,000 more cash than the collar option if prices fall \$5. (8 minutes)
  - Correct the December advice: if the calls expire worthless the client needs 9 more contracts, and buying 8,000 allowances instead would not reach 80%. Fix the workbook figure too. (12 minutes)
  - Add a note to the July 28 fallback steps about the false failures they trigger and 2028 staying under its minimum after the first round of orders. (12 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The proposal says the client has 4,092 allowances of room if it wins at auction, and the workbook says a win will not break policy. The client's past wins were 8,000 or 9,000, which would break two hedge limits. No warning is given. *(reasoning or advice)*
2. The proposal marks collars down for adding margin when prices fall. It never says its own package needs more cash than the collar option after a \$5 fall: \$356,569 against \$324,726. Cash was the CFO's main concern. *(reasoning or advice)*
3. The proposal says about 8 more contracts, or the same in allowances, would keep the client above 80% if the calls expire worthless. Once the September forward delivers, it takes 9 contracts, and buying 8,000 allowances reaches only about 74%. *(fact or figure)*
4. Following the workbook's fallback steps on July 28 makes options A, B and C show false tranche-size failures and trips a check that should read OK. It also leaves 2028 under its minimum after the first tranche. The steps warn of none of this. *(does not work)*

Slips that would do no harm:

1. The cover message compares \$356,569 of cash with \$35,300 last March and calls them the same measure. The March figure is price losses only; the matching figure is \$295,000. *(fact or figure)*

The verdict: The core numbers, limit tests and order list are right, and the recommended package passes every policy limit. But the proposal misleads the client on auction room, on cash compared with collars and on the December top-up, and the workbook's fallback steps trigger false failures.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | better |
| Finish | about the same | better | about the same |
| What it does best | A live workbook tests every policy limit for all five positions, shows failures openly, and feeds a compliant package and a usable dated order list. | It measures every alternative by the client's own policy, shows failures openly, and gives a passing package with usable dated orders and cash figures. | It finds a package that passes every policy limit, shows the failures openly, and backs it with a live workbook and a usable order list. |
| What holds it back | It offers 4,092 allowances of auction room without warning that the client's usual 8,000 to 9,000 win would break its hedge limits. | It never tells the cash-conscious CFO that its package needs more cash than collars, or that a usual-sized auction win would break hedge limits. | It wrongly reassures the client about auction room and never says its package needs more cash than the collars after a price fall. |
| Why this grade | The core figures, policy tests, recommendation and orders hold up, and the treasurer's questions are answered plainly. The missed auction warning, undisclosed cash comparison and rough fallback steps need short fixes, but most professionals would leave bigger gaps. | The core numbers are right, the recommended package passes every limit, and the treasurer's questions are answered within three pages. Some warnings about cash, auctions and the fallback are missing, but Pamela could fix those quickly. | The core numbers, limit tests, recommendation and orders are right, and the treasurer's points are answered plainly. The auction, December and fallback advice has real errors, but these are fixable side points that don't overturn the package. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Net short rebuilt from the position file: 46,992 / 30,500 / 43,300 base and 44,092 / 25,200 / 36,800 low case. All match.
- Volatility over 52 weekly returns on the same contract, including the year-end roll: 26.895%. 95th percentile prices are 41.29 / 53.42 / 63.91. All match.
- Overrun, stressed margin and premium recomputed for today, A, B, C and the recommended package. All match to the dollar.
- All 20 cost scenario figures recomputed. All match.
- Halvorsen statement, open trade equity, initial margin and cash figures (\$4,027, \$61,569, \$295,000, \$356,569) recomputed. All match.
- Dec-28 fill risk recomputed: 9 fills at the order limits gives an overrun of \$1,006,593. Matches.
- Re-mark break-evens with options re-priced: +\$0.72 recommended, +\$1.08 fallback, +\$0.14 for C. All match.
- Searched futures, call and collar mixes at 24 Dec-26, 18 Dec-27 and 12 Dec-28 contracts: some pass at +\$1.20, none at +\$1.30 or above. This supports the claim that little fits beyond +\$1.25.
- Live re-mark run in LibreOffice with July 27 prices and a July 24 row added: volatility window, limits and order prices all update, with no formula errors.
- Fallback typed into the Recommended rows as Re-mark step 5 says: the orders update, but A, B and C pick up a false 7.1 failure.
- Order list checked against tranche size, 5-business-day gap, 30-day limit, August 19 and 26 blackout, clip sizes and order limits. All pass.
- Auction room claim tested against the client's actual auction purchases in the CITSS ledger. It fails.
- Proposal figures compared with the workbook, disclosure text compared with the shell, and all three page images viewed. Figures agree, disclosure is unchanged and the length is within the limit.

Inspector 2:

- Net short rebuilt from Mei Parker's file and the CITSS ledger: 46,992 / 30,500 / 43,300 base and 44,092 / 25,200 / 36,800 low case. Matches.
- A.3 volatility recomputed with same-contract returns across the December roll: 26.895%. 95th percentile prices \$41.29 / \$53.42 / \$63.91. Matches.
- Overrun, stressed margin and premium for today, A, B, C and recommended. All match.
- Total cost at -\$5, 0, +\$5 and +\$15 checked by hand for today, C and recommended. All match.
- Cash figures (\$4,027, \$61,569, \$295,000, \$356,569) and last winter's \$35,300. All match.
- Order list against the desk sheet, policy 7.1 and 7.2, and the August 19 and 26 blackout: limits, tranche sizes (58% / 42%), gap and end date are right.
- Halvorsen statement tie-out: positions, open trade equity, margin and cash agree.
- Workbook recalculated in LibreOffice, then re-marked with a July 24 price row and settlements \$1 higher: volatility window, limits and orders update with no errors.
- Fallback package typed into the Recommended rows as the Re-mark sheet instructs: Limits sheet then shows false failures for A, B and C, and one integrity check trips.
- Room claims re-priced with Black-76: +\$0.72 recommended, +\$1.08 fallback, +\$0.14 for C, and nothing much beyond +\$1.25. All hold.
- December claim tested after the September 15 forward delivery: 8 contracts gives 78.6%, so 9 are needed.
- Auction-room claim tested against the client's past auction lots of 8,000 to 9,000: it fails.
- Proposal layout: three pages including disclosure, disclosure wording unchanged, tables readable, figures found in the workbook.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Net short (base): fifth period 46,992 = 288,492 t (2024-26) - 28,924 surrendered - 212,576 held in CITSS (206,076 CCA + 6,500 offsets, within the 13,483 offset cap); 2027 30,500 = 88,400 - 57,900; 2028 43,300 = 99,500 - 56,200. Low case: 44,092 / 25,200 / 36,800.
   - The work **agrees**
2. Current hedges: 20,000 (5,000 forward + 15 Dec-26) = 42.6%; 4,000 (4 Dec-27) = 13.1%; 0 = 0%. All three are below policy minimums of 80% / 50% / 20%. The Nov 2, 2026 surrender of 28,464 is covered by 128,676 V2025-or-earlier allowances; 8,464 must still move to the compliance account.
   - The work **agrees**
3. New contracts allowed: Dec-26 18 to 24 (top set by the low case, not 100%), Dec-27 12 to 18, Dec-28 9 to 12 (top set by the desk's 12-lot liquidity limit; policy band alone allows 19).
   - The work **agrees**
4. Policy volatility is 26.9% (52 same-contract weekly returns, using the next-Dec column at the roll). 95th percentile prices are about \$41.29 Dec-26, \$53.42 Dec-27, \$63.91 Dec-28. Budget cost is \$4,255,390.
   - The work **agrees**
5. Today's position: 95th percentile cost about \$6,045,600, overrun about \$1,790,200 (fails \$1,000,000); stressed margin \$149,500 (passes). Scenario costs at -5/0/+5/+15: \$3,495,350 / \$3,979,310 / \$4,463,270 / \$5,431,190.
   - The work **agrees**
6. Futures only cannot pass at any permitted contract count: the lowest overrun with stressed margin within \$475,000 is about \$1,045,400 (18/12/11). All new Dec-26 and Dec-27 volume in bought calls cannot pass either: the cheapest case costs \$62,460 in premium against a \$60,000 limit. The answer is a mix of futures and options.
   - The work **agrees**
7. Many mixes pass. Example at 22/15/12 contracts: 14 Dec-26, 7 Dec-27 and 12 Dec-28 futures, plus 8 Dec-26 34/29 collars and 8 Dec-27 36/30 collars gives hedge ratios 89.4% / 62.3% / 27.7%, overrun about \$972,600, stressed margin \$467,950 (initial \$169,950, loss \$298,000), premium \$11,600. At the same count, futures only gives overrun \$915,000 and margin \$530,750 (fails margin).
   - The work **agrees**
8. Orders: at least two tranches, 5+ business days apart, none above 60% of contracts, all between July 28 and August 27, none working August 19 or 26; futures limits are settlement + \$0.25 (\$31.45 / \$33.30 / \$35.20), calls at the offer, puts at the bid.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
