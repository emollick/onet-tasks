# Design a coffee price hedge for a roaster

[All jobs](../../../README.md) › [Sales](../../README.md) › [Securities, Commodities, and Financial Services Sales Agents](../README.md) › everyday assignment for O\*NET task 23207

> **O\*NET task:** Devise trading, option, or hedge strategies.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Design a futures and options hedge for a coffee roaster's 2027 purchases, and write the client proposal with a supporting workbook. |
|:---|:---|
| Employer (invented) | Alviso Commodity Brokers, Inc., San Jose, CA |
| To hand over | Client hedge proposal (Word) and supporting Excel workbook |
| Time a person needs from scratch | **13 hours** (three estimates: 13, 13, 14) |
| Left for a person after the AI | **25 minutes**, so 96.8% of a person's time is saved (three judges: 25 minutes, 25 minutes, 26 minutes) |
| Mistakes that matter | **3**, and 1 harmless slip |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Ticket HD-2286**  
> **Queue:** Commercial hedge desk, Alviso Commodity Brokers, Inc., San Jose  
> **Opened:** Thu 10/15/2026, 8:35 a.m., by Ethan Carlson for Diana Morgan  
> **Client:** Calero Creek Coffee Roasters, Inc. (acct ACB-4471)  
> **Account broker:** Wayne Gonzalez  
> **Due:** Mon 10/19/2026, 10:00 a.m.
>
> **Request:** Coffee hedge proposal, March through September 2027
>
> Calero Creek wants price cover on the arabica it still has to fix against the March, May, July and September 2027 "C" contracts. Work out the hedge strategy and write the proposal. Virginia Hart's email says what they need and how the coffee is sold. Their coverage report and hedge policy came with it.
>
> Give them one recommendation, with specific trades for each contract month that they can approve as written. It has to fit their policy. Answer everything Virginia asks for in her email, including the two comparisons for Arthur Stephens.
>
> Use the 10/14 settlements in the desk file and date the proposal 10/15. Wayne will update prices before the call on Tuesday 10/20. They already hold two March futures; the statement is attached. Follow the desk standard for contents, rates and disclosures.
>
> **Hand over:**
>
> 1. The client proposal, Word (.docx), four pages at most. It goes to Virginia Hart, Arthur Stephens and Debra Scott after Harold Morales has reviewed it.
> 2. The workbook behind it, Excel (.xlsx), with live formulas, so Wayne can put in new prices and see the results change.
>
> **Attached:**
>
> - Hart_hedge_request_2026-10-14.eml
> - Calero_Creek_green_coverage_2026-10-13.xlsx
> - Calero_Creek_hedge_policy_2026.pdf
> - KC_settlements_2026-10-14.xlsx
> - Position_statement_ACB-4471_2026-10-14.pdf
> - Desk_standard_hedge_proposals.docx

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Calero\_Creek\_green\_coverage\_2026-10-13.xlsx](inputs/Calero_Creek_green_coverage_2026-10-13.xlsx) · Excel workbook, 11 KB
- [Calero\_Creek\_hedge\_policy\_2026.pdf](inputs/Calero_Creek_hedge_policy_2026.pdf) · PDF, 5 KB
- [Desk\_standard\_hedge\_proposals.docx](inputs/Desk_standard_hedge_proposals.docx) · Word document, 37 KB
- [Hart\_hedge\_request\_2026-10-14.eml](inputs/Hart_hedge_request_2026-10-14.eml) · email, 2 KB
- [KC\_settlements\_2026-10-14.xlsx](inputs/KC_settlements_2026-10-14.xlsx) · Excel workbook, 17 KB
- [Position\_statement\_ACB-4471\_2026-10-14.pdf](inputs/Position_statement_ACB-4471_2026-10-14.pdf) · PDF, 3 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Calero\_Creek\_hedge\_proposal\_2026-10-15.docx](output/Calero_Creek_hedge_proposal_2026-10-15.docx) · Word document, 44 KB
- [Calero\_Creek\_hedge\_workbook\_2026-10-15.xlsx](output/Calero_Creek_hedge_workbook_2026-10-15.xlsx) · Excel workbook, 69 KB

Calero\_Creek\_hedge\_proposal\_2026-10-15.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Calero_Creek_hedge_proposal_2026-10-15.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Calero_Creek_hedge_proposal_2026-10-15.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> I've finished the Calero Creek proposal (four pages) and the workbook behind it. The proposal is ready for Harold Morales to review. It uses the 10/14 settlements and is dated 10/15.
>
> **Recommendation:** keep the two March futures and add 16 contracts.
>
> | Month | Trade | 10/14 price (cents/lb) | Unpriced coffee covered |
> |---|---|---|---|
> | March | Buy 5 futures | 284.60 | 66.0%, with the two held |
> | May | 5 collars: buy 290 calls, sell 270 puts | 0.70 net | 59.8% |
> | July | Buy 4 of the 300 calls | 23.37 | 42.2% |
> | September | Buy 2 of the 300 calls | 24.41 | 29.6% |
>
> - **Cash to open:** \$140,809.
> - **Policy fit:** it passes every limit. Premium and commission are \$55,071 against \$60,000, and margin cash is \$280,903 against \$290,000.
> - **Arthur's comparisons:** both break the policy. Futures for everything needs \$451,850 on the margin test. 300 calls for everything costs \$128,946 and doesn't hold March and May below 295.
>
> **Before the Tuesday call**
> 1. **The strikes have little room.** If all months move together, they stop fitting the policy at about 2 cents up (premium) or 5 cents down (margin). The workbook's Strike check tab shows which strikes pass at the new prices.
> 2. **Wayne needs to update futures and options together.** A check fails if only one is new. The Word file isn't linked, so new figures must be copied in.
> 3. **March and May aren't fully protected.** The policy leaves part of each month open. The average for all the coffee goes over 295 if "C" passes about 316 for March or 301 for May. The proposal says so and suggests Virginia fix some uncovered lots now.
>
> **My assumptions, please confirm**
> - The premium counts against the FY2027 limit even though it is paid in October 2026.
> - The order limits are my suggestion: 2.00 cents over settlement for futures and 0.75 for options. If every option fills at its limit, premium and commission come to \$58,165.
> - The 20-cent trigger for calling Arthur about cash, and the matching of contracts to importer lots, are also mine.
> - Collar margin uses the desk's estimate. Marlin Point's SPAN run sets the actual figure.
>
> Files are in output/:
> - Calero_Creek_hedge_proposal_2026-10-15.docx
> - Calero_Creek_hedge_workbook_2026-10-15.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 25 minutes | 3 | 1 |
| Without it | 22 minutes | 3 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **20 minutes**. The trades, sizes, costs and comparisons are right, and the workbook updates properly. But the proposal misleads the finance chief about how soon cash is due and how easily a limit breaks, so those lines need correcting before signature.
  - Correct the promise to warn the finance chief about cash only after a 20-cent fall; say payments can start with the first fall, and give dollar amounts. (10 minutes)
  - Tell the client that a fall of about 5 cents would push the plan past its \$290,000 margin cash limit, and say what happens then. (10 minutes)
- **22 minutes** (counts). The trades, sums and comparisons hold up and fit the client's policy at the stated prices. But the client would sign with a wrong idea of how soon cash is needed and how easily its limit breaks.
  - Correct the promise to call the finance chief after a 20-cent fall: the account has no spare cash, so almost any early fall brings a cash demand. (10 minutes)
  - Warn that a price fall of about 5 cents would push the plan over the client's \$290,000 cash limit, and say what happens then. (12 minutes)
- **25 minutes**. The trades, figures and comparisons are sound and fit the client's policy. But the proposal misleads the finance chief about when cash is due, omits how easily a limit breaks, and contradicts itself on expiring options.
  - Correct the promise to call the finance chief after a 20-cent fall: say cash is due from the first drop, and give dollars needed per cent or for smaller falls. (10 minutes)
  - Warn the client that a price fall of about 5 cents would push the plan over its \$290,000 margin cash limit, and say what happens then. (10 minutes)
  - Reword the expiry advice so it says cover ends only if the option expires worthless; otherwise it becomes a futures contract that stays on as the hedge. (5 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The proposal promises to call the finance chief about cash, before it is needed, once prices fall 20 cents. The account opens with no cushion above required margin, so cash is needed far sooner; 20 cents loses \$52,500 on March alone. *(reasoning or advice)*
2. The proposal says the plan fits the \$290,000 margin cash limit but never warns that a fall of about 5 cents would break it. The workbook shows that failure; the client should have been told and given that trigger. *(missing)*
3. The proposal says coffee has no cover once an option expires, then says some options become futures that stay on as the hedge. Cover ends only if the option expires worthless, a point this first-time options user asked about. *(reasoning or advice)*

The verdict: The trades, costs, price tables and both comparisons are correct and fit the client's policy at October 14 prices. The weak spot is falling prices: the cash warning comes too late, a nearby policy breach goes unmentioned, and the option expiry advice contradicts itself.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | about the same | about the same |
| Clarity | about the same | better | better |
| Finish | better | better | better |
| What it does best | It gives one trade plan that passes every policy limit, with correct sizing, costs and price outcomes, backed by a live workbook that retests strikes. | It gives specific trades for each month that pass every policy limit, with correct figures and a live workbook that retests them when prices change. | One set of specific trades that meets every policy limit, with each hedge matched to the client's own coffee lots and fix-by dates. |
| What holds it back | The cash warning is set at a 20-cent fall, though margin calls would start much sooner and a 5-cent fall breaks the margin limit. | Its cash warning is set too late: margin calls could start well before a 20-cent fall, and the thin policy headroom is not explained. | It understates how soon margin cash will be called, promising a warning only after a 20-cent fall when the account opens with no cushion. |
| Why this grade | The trades fit every client limit and the figures check out. All of Virginia's questions are answered in four pages. The late cash warning and muddled expiry wording are real faults, but quick to fix at review. | The trades fit a tight policy, the sums hold, and every client question is answered in four readable pages. The cash-call trigger and one expiry sentence need fixing, but both are quick edits at review. | The trades, sizes and costs are right, fit a tight policy and answer every question asked, with a working live workbook. The cash-warning trigger and one muddled expiry line need fixing, but each is a sentence-level correction. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **25 minutes**. The trades, sums and policy checks hold up and the workbook recalculates. But two statements the client would rely on when signing are wrong: when cash will be demanded, and whether more March cover is allowed.
  - Replace the promise to call the finance chief only after a 20-cent fall: cash demands can start within the first few cents, so say so and give dollar examples. (10 minutes)
  - Correct the claim that policy leaves no room for an eighth March contract; say it would fit with different option strikes, and what that would cost the client. (15 minutes)
- **25 minutes** (counts). The trades, costs, policy checks and comparisons are sound and answer the client's questions. But two sentences would mislead the people signing: when cash will be demanded, and whether more March cover is possible.
  - Correct the promise to warn the finance chief after a 20-cent fall: the account has no spare cash, so payment demands can start with the first small drop. (10 minutes)
  - Correct the claim that policy leaves no room for another March contract: one fits if other option strikes change, with weaker protection elsewhere. State that trade-off. (15 minutes)
- **26 minutes**. The trades, costs, policy checks and comparisons are sound and answer the request. But a few sentences would mislead the people signing about when cash is demanded, what their policy allows and what happens when options expire.
  - Correct the promise to warn the finance chief after a 20-cent fall: cash demands can start with the first small drop, so say that and suggest a cash reserve. (10 minutes)
  - Reword the claim that policy leaves no room for another March contract: an eighth fits if option strikes change, at the cost of weaker protection elsewhere. (12 minutes)
  - Correct the line saying coffee has no cover once an option expires: that is true only if it expires worthless; otherwise it becomes a futures contract. (4 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The proposal promises to call the finance chief about cash, before it is needed, once a month falls 20 cents. The account opens with no cushion, so cash demands start within the first few cents. A 20-cent March fall alone costs \$52,500. *(reasoning or advice)*
2. It tells a first-time options user that coffee has no cover once the option expires. The next bullet correctly says an option that finishes in the money becomes a futures contract and stays on as the hedge. Cover ends only if it expires worthless. *(fact or figure)*
3. It says the client's policy leaves no room for another March contract. The policy allows eight, and an eighth fits every limit if other option strikes are changed. This is a trade-off the client should have been shown, not a policy block. *(reasoning or advice)*

Slips that would do no harm:

1. The note on rising policy minimums names May and July but omits September, which needs 35% from November 23. It also does not say the trades would then fall short: May 59.8% against 60%, July 42% against 50%, September 30% against 35%. *(missing)*

The verdict: The recommended trades, costs, policy checks and price tables are correct, and every question the client asked is answered. Before it goes out, fix the late cash-warning trigger, the contradictory note on option expiry, and the claim that policy rules out another March contract.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | about the same | about the same |
| Clarity | about the same | better | better |
| Finish | better | better | better |
| What it does best | It gives specific trades for each month that pass every policy limit, with a live workbook that tests which strikes still work at new prices. | It gives exact trades that pass every policy limit, with correct volumes, costs and price outcomes, and matches each hedge to named coffee lots. | Specific trades for each month that pass every policy limit, backed by a live workbook showing which strikes still work when prices move. |
| What holds it back | It promises a cash warning only after a 20-cent fall, though margin calls would start within the first few cents. | It promises a cash warning only after a 20-cent fall, though margin calls would start within the first few cents. | It promises a cash warning only after a 20-cent fall, though margin calls could start much sooner, and overstates what the policy forbids. |
| Why this grade | The volumes, costs and policy tests are right, and every client question is answered in four pages. Three sentences on cash calls, option expiry and March sizing need correcting in review, but the recommended trades stand. | The trades fit the client's rules, the sums are right, every question is answered and the workbook updates with new prices. Three misleading sentences need correcting at review, but the recommendation itself stands. | The volumes, trades, costs and policy checks are right, and every client question is answered within four pages. A few sentences about cash calls, expiry and policy room need correcting at review, but the recommendation stands. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt unpriced volume from the coverage report: 397,449 / 313,287 / 355,120 / 253,201 lb. Matches. Robusta, outright, fixed and December lots are correctly left out, and decaf and planned lots are counted.
- Policy bands from 10/15/2026 to each first notice day: 60-80%, 50-70%, 35-55%, 20-40%. Contract ranges and hedge shares are correct.
- Strikes, premiums, deltas, futures settlements and expiry/notice dates checked against the desk file. All price cells are identical.
- Recalculated premium and commission (\$55,071), initial margin (\$96,690), cash to send (\$140,809.25) and section 7 margin cash (\$280,902.50). All match.
- Effective ceilings with commission rules (284.73, 290.83, 323.44, 324.48, held futures 282.03) are correct.
- The five-price outcome table, hedged and 'nothing more', agrees with the desk standard's effective-price method.
- Futures-for-all and 300-calls-for-all comparisons: premium, margin, cash, 40-cent fall, ceilings and averages are all correct.
- Side claims checked: May futures would take margin cash to \$303,650; break-evens near 316 and 301; room to fix 69,000 and 45,000 lb; loss of \$263,325 at 220; totals at order limits of \$58,165; November 22 band step; May 2 notice date. All correct.
- Lifting schedule: lots, importers, fix-by dates and contract counts agree with the coverage report and add up to the contracts held.
- Recalculated the workbook in LibreOffice with prices at +2, +3.35 and -5 cents, and with changed trade types and sizes. Results flow through, limits fail where they should, and there are no error cells.
- The message's claim that strikes stop fitting at about 2 cents up or 5 cents down was confirmed by re-running the workbook.
- Disclosure paragraph matches the desk standard word for word. The proposal is four pages, has the approval block, and all page images are readable.

Inspector 2:

- Unpriced volume by month rebuilt from the coverage report: 397,449 / 313,287 / 355,120 / 253,201 lb, total 1,319,057. Matches.
- Policy bands, contract ranges and shares hedged recomputed from first notice dates. Match Table 2.
- Settlements, strikes, deltas and dates compared cell by cell with the desk file. Only the header text differs.
- Premium \$54,675, commission \$519.75, margin \$96,690, excess equity \$11,075.50 and cash to open \$140,809.25 recomputed. All match.
- Policy tests recomputed: premium \$55,071, margin cash \$280,902.50, caps 284.73 and 290.83. All match.
- Outcome table, the 316 and 301 crossover prices, and both comparisons for Arthur checked against the formulas. Correct.
- Lifting groups, fix-by dates, expiry and notice dates and lb per contract traced to the inputs. Correct.
- Workbook recalculated in LibreOffice at base prices, with a 6-cent rise, and with other strikes. Results flow through and the checks respond properly.
- Disclosure wording compared with the desk standard. It is used as written.
- Four proposal pages viewed: within the page limit, readable, approval block present.
- Claim that policy leaves no room for another March contract tested with other listed strikes. It does not hold.
- 20-cent cash trigger tested against the account funding in Table 4. It does not hold.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Unpriced arabica by contract month: March 397,449 lb; May 313,287 lb; July 355,120 lb; September 253,201 lb. This is unfixed PTBF plus planned volume from the coverage report. It excludes fixed bags (including half of G-2627 and all of G-2646), outright lots, robusta and the December lot G-2619. Rounding of a few lb is fine.
   - The work **agrees**
2. Contracts allowed by the policy bands at 37,500 lb each: March (4 months to notice, 60-80%) 7 or 8 in total, so 5 or 6 new on top of the 2 held; May (6 months, 50-70%) exactly 5; July (8 months, 35-55%) 4 or 5; September (10 months, 20-40%) exactly 2.
   - The work **agrees**
3. Structure: March and May coffee is sold at fixed prices, so each hedge there must cap C at or below 295.00 including premium and commission, using futures or collars and no call spreads. July and September coffee can be repriced and the client wants to benefit if prices fall, so purchased calls (or call spreads) suit it, not futures.
   - The work **agrees**
4. Any recommendation must pass two limits: net premium plus option commissions at or below \$60,000, and initial margin plus the 40-cent fall test at or below \$290,000, including the 2 existing futures (\$20,900 margin plus \$30,000 loss). March all in futures plus May all in futures fails the margin limit: 7 + 5 contracts = \$303,650.
   - The work **agrees**
5. One recommendation that complies (others can): March buy 5 futures at 284.60; May 5 collars, buy 290 call at 24.28 and sell 270 put at 23.58 (net 0.70, cap about 290.83); July buy 4 300 calls at 23.37; September buy 2 300 calls at 24.41. Net premium \$54,675 plus \$396 option commission = \$55,071. Total initial margin \$117,590; margin test \$280,903. Cash to send about \$140,809 after the \$31,975.50 account equity.
   - The work **agrees**
6. Effective C on all unpriced coffee for that recommendation at 220/260/300/340/380: March 262.24/275.83/289.41/302.99/316.57; May 250.42/266.48/294.51/310.57/326.63; July 229.90/269.90/309.90/333.00/356.11; September 227.25/267.25/307.25/335.40/363.55. With no new hedge, March is 231.71/264.16/296.61/329.06/361.51 because of the two existing futures at 281.90; the other months equal the market price.
   - The work **agrees**
7. Comparisons at the same size (5/5/4/2 new contracts): all futures costs no premium but needs \$181,850 initial margin and \$451,850 on the margin test, over the \$290,000 limit; cash to send about \$150,271. All 300 calls costs \$128,550 premium plus \$396 commission, over the \$60,000 limit, and caps March near 319 and May near 321, above the 295 budget; cash to send about \$117,871.
   - The work **agrees**
8. Dates: options expire 2/12, 4/9, 6/11 and 8/13/2027; first notice days are 2/18, 4/22, 6/22 and 8/23/2027. Signed lots have fix-by dates on or before option expiry, so each hedge can be lifted as lots are fixed, with nothing left open at expiry or first notice.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
