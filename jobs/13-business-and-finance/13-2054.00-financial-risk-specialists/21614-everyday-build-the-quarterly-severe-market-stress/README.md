# Build the quarterly severe-market stress test

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Financial Risk Specialists](../README.md) › everyday assignment for O\*NET task 21614

> **O\*NET task:** Devise scenario analyses reflecting possible severe market events.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Devise two new severe-market scenarios, run them with two historical replays on a health system's investments and swaps, and write up the results for its risk committee. |
|:---|:---|
| Employer (invented) | St. Brendan Pacific Health, San Francisco, CA |
| To hand over | Word committee paper and supporting Excel workbook |
| Time a person needs from scratch | **34 hours** (three estimates: 32, 34, 36) |
| Left for a person after the AI | **32 minutes**, so 98.4% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistakes: 30 minutes, 32 minutes, 35 minutes) |
| Mistakes that matter | **2**, and 3 harmless slips |
| The AI worked for | 15 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Margaret Castillo <margaret.castillo@stbrendanpacific.org>  
> **To:** Timothy Smith <timothy.smith@stbrendanpacific.org>  
> **Date:** Monday, January 12, 2026, 9:14 AM  
> **Subject:** Q4 market stress test for the Investment Risk Committee
>
> Hi Timothy,
>
> Happy new year, and I hope you got a proper break. Thank you for picking up the stress testing from Ethan. I'm really glad it's with you.
>
> The Investment Risk Committee meets on Thursday, January 29, and I'd like you to put together the Q4 stress test on our December 31 positions. Please keep the 2008-09 and 2022 replays, and devise the two new scenarios the Committee asked for in October: the AI-led equity collapse Grace raised, and Samuel's disorderly sell-off in long Treasuries. The October minutes have what each of them said. How severe they are and how the pieces move together is your call. Just show the Committee why you chose what you did.
>
> Regina also wants a plain answer on what it would take to get us down to 150 days cash on hand.
>
> Two things to send me, please:
>
> 1. The committee paper in Word, three to five pages including the shock table. Ethan's Q3 paper is a good guide to length and layout, though the new scenarios need more explanation than he had to give. Include how the two replays have moved since Q3.
> 2. The supporting workbook in Excel. Ethan's lived in the old risk platform, which is gone, so you'll be building this one fresh. Please set it up so we can drop in new positions and shocks next quarter.
>
> Everything is attached: holdings and sensitivities from Ama, swaps and debt from Silvia, the factor library, our stress testing standard, the minutes and the Q3 paper.
>
> If I could have both by end of day Wednesday, January 21, I'll have time to read them properly before the pack goes out.
>
> Thanks so much,  
> Margaret
>
> Margaret Castillo  
> Director, Treasury Risk  
> St. Brendan Pacific Health, San Francisco

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Factor\_Shock\_Library\_2025Q4.xlsx](inputs/Factor_Shock_Library_2025Q4.xlsx) · Excel workbook, 12 KB
- [Holdings\_Sensitivities\_2025-12-31.xlsx](inputs/Holdings_Sensitivities_2025-12-31.xlsx) · Excel workbook, 15 KB
- [IRC\_Minutes\_2025-10-23.docx](inputs/IRC_Minutes_2025-10-23.docx) · Word document, 38 KB
- [IRC\_Stress\_Paper\_2025Q3.docx](inputs/IRC_Stress_Paper_2025Q3.docx) · Word document, 39 KB
- [Swaps\_Debt\_Liquidity\_2025-12-31.xlsx](inputs/Swaps_Debt_Liquidity_2025-12-31.xlsx) · Excel workbook, 15 KB
- [TRS-014\_Market\_Stress\_Testing\_Standard\_v3.2.pdf](inputs/TRS-014_Market_Stress_Testing_Standard_v3.2.pdf) · PDF, 63 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [IRC\_Stress\_Paper\_2025Q4.docx](output/IRC_Stress_Paper_2025Q4.docx) · Word document, 81 KB
- [Stress\_Test\_Workbook\_2025Q4.xlsx](output/Stress_Test_Workbook_2025Q4.xlsx) · Excel workbook, 244 KB

IRC\_Stress\_Paper\_2025Q4.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="IRC_Stress_Paper_2025Q4.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="IRC_Stress_Paper_2025Q4.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Margaret,
>
> The committee paper (five pages, including the shock table) and the supporting workbook are ready.
>
> **Results**
>
> | | Start | 2008-09 | 2022 | AI collapse | Long-end sell-off |
> |---|---|---|---|---|---|
> | Loss, \$ millions | – | 1,825 | 1,340 | 1,453 | 1,386 |
> | Long-Term Pool loss | – | **28.1% (red)** | 20.0% | 22.4% | 21.1% |
> | Collateral call / (return), \$ millions | – | 69 | (10) | 39 | (10) |
> | Days cash on hand | 215 | 160 | 177 | 172 | 176 |
>
> - **Regina's question:** reaching 150 days takes a loss of about \$2.03 billion, or 30% of unrestricted investments. That is 1.19 times 2008-09, with US large cap down 54%. A repeat of 2008-09 plus \$325 million of operating losses or unplanned capital spending would also do it.
> - **Replays since Q3:** little has changed. Each is about one day better, and losses are slightly larger because the portfolio grew.
>
> **Please look at these before the pack goes out**
>
> 1. **The red result.** This is the third red quarter in a row. I recommend no equity sales now. I do recommend that Grace bring two options to the next meeting: move about \$356 million into Treasuries, or formally accept the risk. This goes further than Ethan's paper, so you may want to speak to her and Regina first.
> 2. **Cash to debt.** In a severe fall it turns red at 155 days, before we reach the 150 day floor.
> 3. **Scenario severity is my judgment.**
>    - My first long-end draft had equities down about 25%. It gave nearly the same answer as the scenario the Committee dropped, so I made it harsher, and deepened the AI shocks as well.
>    - The AI result relies on bonds rallying. Without that, the Long-Term Pool loss is 25.0%, at the edge of red.
> 4. **Early warning levels.** The watch levels are my proposals, based on past episodes.
>
> **Data used as received**
> - Private fund values are from September 30.
> - Operating expense runs to November 30 and is unaudited.
> - I had no Q3 holdings, so the quarter-on-quarter changes are explained by asset class only.
>
> **Workbook:** paste next quarter's files over the matching tabs and type the new shocks in one table; the README gives the steps. I checked it against a separate calculation and a trial run with changed positions, and both matched. Ethan's four Q3 scenarios also come out 2% to 3% above his figures, in line with portfolio growth. I tested it in LibreOffice, not Excel, so please confirm the Summary tab shows "ALL PASS" when you open it.
>
> Files are in output/:
> - IRC_Stress_Paper_2025Q4.docx
> - Stress_Test_Workbook_2025Q4.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 32 minutes | 2 | 3 |
| Without it | 10 minutes | 1 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **10 minutes**. The figures, scenarios, 150-day answer and reusable workbook are sound and complete. But one recommendation tells the Committee it has about twice the room it really has before its debt measure turns red.
  - Correct recommendation 3: the \$325 million margin only protects the 150-day floor. Say the cash-to-debt limit turns red after about \$167 million, and which margin to guard. (10 minutes)
- **10 minutes** (counts). The paper and workbook answer everything asked and the model's checks pass. But one recommendation gives the Committee a safety margin about twice too large for one of its two measures, which could mislead spending approvals.
  - Correct recommendation 3: the \$325 million margin only protects the 150-day cash floor; the cash-to-debt limit is breached after about \$167 million, so give that figure too. (10 minutes)
- **10 minutes**. The calculations hold up, both new scenarios are well argued and the 150-day question is answered plainly. But one recommendation gives the Committee a safety margin about twice what one of its two measures allows.
  - Correct recommendation 3: the \$325 million margin covers only the 150-day cash floor; the debt measure turns red after about \$167 million, so state that tighter limit. (10 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. Recommendation 3 gives \$325 million as the margin to protect for both days cash and cash to debt. That is only the room above the 150-day floor. Cash to debt would turn red after about \$167 million, roughly half as much. *(reasoning or advice)*

Slips that would do no harm:

1. The paper says the Long-Term Pool loss is amber or worse because only 14% of unrestricted money sits in the Operating Pool. That loss is measured on the Long-Term Pool alone, so its cause is what that pool holds, mainly listed and private equity. *(reasoning or advice)*

The verdict: The stress results are correct, the two new scenarios are well justified, and the workbook recalculates properly with new data. The main flaw is advice that overstates the safety margin on cash to debt; one explanation of the Long-Term Pool loss is also wrong.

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
| What it does best | Two well-reasoned new scenarios, each shock tied to a historical episode, backed by a live, reusable workbook with built-in checks. | Two well-reasoned new scenarios with a stated basis for every shock, backed by a live, checked workbook that can be reused next quarter. | Builds two coherent new scenarios with every shock justified against past episodes, backed by a live, self-checking workbook that can be reused next quarter. |
| What holds it back | Recommendation 3 gives \$325 million as the margin for both cash measures, but cash to debt would turn red after about \$167 million. | Recommendation 3 offers \$325 million as the safety margin for cash to debt too, when that measure turns red after about \$167 million. | Recommendation 3 tells the Committee to protect \$325 million, but cash to debt turns red after only about \$167 million. |
| Why this grade | It answers every request, including the 150-day question, in five clear pages with a working, reusable model. One recommendation overstates a safety margin, but the paper itself warns that cash to debt turns red first, and it is easily corrected. | It answers everything asked within five pages, follows the house standard, and gives the 150-day answer plainly. One recommendation overstates a safety margin, but the paper itself warns that cash to debt turns red first, at 155 days. | It answers every request, including the 150-day question in plain terms, with a reusable live workbook. One recommendation overstates a safety margin, but the paper itself flags that cash to debt fails first, so the fix is one line. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The results follow the house standard, both new scenarios are justified and the 150-day answer is correct. The remaining faults are loose wording and a future-quarter workbook case that fails its own checks; none changes a committee decision.
- **Nothing** (the middle answer). The results, trigger breaches and 150-day answer are sound, and the paper meets the request and standard. The loose wording changes no decision, and the workbook fault needs a future result below 150 days and then shows failed checks.
- **Nothing**. The figures are sound, all requested scenarios are explained, and the 150-day question gets a correct, plain answer. The faults are loose wording and a rare workbook case that visibly fails its checks; none changes a result or decision.

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **30 minutes**
  - Restate the comparison in the paper's summary and the cover message as \$2.16 billion against \$1.83 billion, both on all investments, and label \$2.03 billion as the cushion including collateral. (10 minutes)
  - Change the four multiple formulas on the Reverse stress tab to show the solver's answer when a scenario breaches 150 days, then test with a harsher scenario and confirm checks pass. (20 minutes)
- **32 minutes** (counts)
  - Reword the paper's summary and cover message to compare total investment losses, \$2.16 billion against \$1.83 billion, and explain that \$2.03 billion is the unrestricted cushion including collateral. (12 minutes)
  - Change the four multiple formulas to test today's days cash, not the stressed figure, so the solver's answer shows; then test with a harsher scenario and recheck results. (20 minutes)
- **35 minutes**
  - Reword the paper's summary and 150-day section, and the cover message, to compare \$2.16 billion with \$1.83 billion on all investments, explaining \$2.03 billion separately as the unrestricted cushion including collateral. (15 minutes)
  - Remove the condition that forces zero from the four multiple formulas on the Reverse stress tab, then test with a harsher scenario that the multiple, 150 days and checks come out right. (20 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The 150-day answer sets a \$2.03 billion loss beside \$1.83 billion for 2008-09 and calls it one-fifth worse. The first counts unrestricted money plus collateral, the second all investments. Like for like it is \$2.16 billion against \$1.83 billion. *(wording)*
2. If a future scenario already falls below 150 days, the workbook reports a multiple of 0.00, shows an unstressed 215 days and fails its checks. It should give a multiple just under 1, which its own solver finds. *(does not work)*

Slips that would do no harm:

1. The paper says the Long-Term Pool loss is amber or worse because only 14% of unrestricted money sits in the Operating Pool. That loss is measured on the Long-Term Pool alone; its own equity, private asset and credit holdings cause it. *(reasoning or advice)*
2. The long-Treasury scenario says flatly that the dollar falls 5%. The shocks used have it falling 5% against developed currencies but rising 5% against emerging ones, and the paper never explains the split. *(wording)*
3. The workbook's guide says its checks fail if a swap rate shock goes beyond the 300 basis point table. The 2022 reverse stress uses about 378, yet everything shows as passed. The results are not affected. *(does not work)*

The verdict: The stress results are accurate, and the two new scenarios are well reasoned and clearly sourced. The 150-day answer compares two losses measured differently, and the workbook's reverse stress breaks if a future scenario falls below 150 days.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | better |
| Finish | about the same | better | about the same |
| What it does best | Builds two coherent new scenarios with a stated basis for every shock, then turns the repeated red result into a concrete decision for the Committee. | Both new scenarios are tailored to what members asked for, with every shock justified against past episodes and tied to specific holdings and collateral calls. | Builds two coherent new scenarios with every shock justified from past episodes, and turns the repeated red result into a clear decision for the Committee. |
| What holds it back | The summary's 150-day answer sets an unrestricted-only loss beside a total-portfolio loss, so the two dollar figures do not match the "one-fifth worse" claim. | The headline 150-day answer compares two losses measured on different bases, and the workbook's reverse stress breaks if a future scenario falls below 150 days. | The 150-day answer puts losses measured on two different bases side by side, so a careful committee member could be confused. |
| Why this grade | The main results hold up, every request is answered within five pages, and the workbook is live and reusable. The flaws are one mismatched comparison, a workbook failure in an unlikely future case and some loose wording. | It delivers everything asked, within the page limit, with well-argued scenarios, practical recommendations and a live reusable workbook. The confirmed faults need a sentence and a formula fixed but leave this quarter's results and the 1.19 multiple intact. | Everything requested is here, within five pages, with sound headline figures, well-argued scenarios and practical recommendations. The workbook is live and reusable. The mismatched loss comparison needs one sentence fixed, and the workbook fault affects only an unlikely future case. |

<details>
<summary>1 report that did not hold when checked</summary>

- 'If bonds did not rally, DCOH would be 168 and the LTP loss 25.0%, at the edge of the red trigger' hides two further assumptions. The test also freezes swap rates, which removes the whole \$39m collateral call, and sets the breakeven shock to zero. If only the Treasury rally is removed and the rest of the scenario stays, the LTP loss is over the red trigger, not at its edge.
  - Dropped: Holding all rates flat, swaps and breakevens included, is a fair reading of no rally. The stricter version gives 25.09% and 166.7 days, still the edge of red.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the TRS-014 model in Python from inputs/ (40 holdings, 7 swaps, 4 scenarios). Every line of the results table matches: losses, LTP %, swap mark-to-market, calls, DCOH, cash to debt, liquidity and illiquid share.
- Solved the reverse stress separately: 1.186x, 1.758x, 1.535x and 1.670x, all matching. Cash to debt at 1.10x falls at 155 days, also matching.
- Compared the replay shocks and the pasted input tabs with the source files cell by cell. No differences.
- Checked the basis given for each new shock against the library episodes (E00 x 0.44, E23 multiples, swap gaps, ranges). All hold, and no shock is outside the library range.
- Recomputed the side figures: \$1.09bn tech exposure, 43% outside listed equity, \$356m switch giving 25.0% and 166 days, 138 days without T4, \$510m bank-backed bonds, \$557m unfunded. All match.
- Re-ran the Q3 paper's 2020 and -25%/+100bp scenarios on December positions. The 2% to 3% differences claimed in the message are right.
- Traced the workbook's formula dependencies. There is no true circular reference, and the checks read ALL PASS after recalculation in LibreOffice with threaded calculation switched off.
- Typed a harsher AI scenario (DCOH 148.5) into the Shocks tab. The main results were right, but the reverse stress returned a multiple of 0.00x.
- Re-ran the 'bonds do not rally' and 'dollar rallies' sensitivities in several versions. The 'bonds do not rally' figures hold only if swap rates and breakevens are also frozen.
- Viewed all five pages of the paper. Trigger shading, chart and tables are readable and match the text; length is within three to five pages.

Inspector 2:

- Rebuilt the whole TRS-014 calculation in Python from inputs/: investment loss, LTP loss, swap value, collateral calls, one-notch memo, DCOH, cash to debt, five-day coverage and illiquid share all match the paper and workbook for all four scenarios
- Solved the reverse stress separately: 1.186x 2008-09, 1.758x 2022, 1.535x AI, 1.670x long end, with a cushion of \$2,032m and \$325m left after 2008-09; all match
- Recomputed the sensitivities (tech down 80%, no bond rally, both scenarios together, dollar rally, \$356m switch, DCOH without T4, lagged marks, data center test); all match
- Checked both replay columns, the E00 x 0.44 and E23 multiples, the watch levels and every library basis citation against the factor library; all correct
- Checked the Q3 comparison figures against the Q3 paper and re-ran the dropped 2020 and -25%/+100 bp scenarios; losses come out 2% to 3% above Q3, as the message claims
- Dependency trace of 12,927 workbook formulas found no circular references
- Roll-forward trial with shuffled and resized holdings, one new holding, a changed episode code and new shocks: workbook results matched my separate model, and its negative-rate check correctly flagged one of my test shocks
- Viewed all five paper pages and the workbook page images: nothing cut off or unreadable, trigger shading correct, paper within the five-page limit

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Starting position at December 31, 2025: total investments \$7,611.95m, unrestricted \$6,755.9m, Long-Term Pool \$5,818.6m; daily cash operating expense \$31.49m ((12,136.4 - 641.9)/365); days cash on hand 214.5; cash to debt 1.52x on \$4,437.9m of debt; five-day coverage 3.75x; illiquid share 20.9%; swap mark-to-market -\$61.0m with \$10.2m posted.
   - The work **agrees**
2. 2008-09 replay (library episode E08 applied unchanged): investment loss \$1,825m (24.0%); LTP loss 28.1% (red); swap mark-to-market -\$159.1m; collateral call \$68.7m (Harbourgate 33.0, Merrion 31.5, Dunmore 4.2, Kestrel 0); memo call one notch lower \$103.9m; DCOH 160.3 (amber); cash to debt 1.14x (amber); coverage 2.86x (amber); illiquid share 25.9% (amber).
   - The work **agrees**
3. 2022 replay (E22 applied unchanged): investment loss \$1,340m (17.6%); LTP loss 20.0% (amber); swap mark-to-market +\$36.9m; \$10.2m of posted collateral returned, with no credit for more; DCOH 177.4 (amber); cash to debt 1.26x (amber); coverage 3.10x (green); illiquid share 24.7% (green).
   - The work **agrees**
4. Reverse stress on the 2008-09 replay: DCOH reaches 150 at about 1.19 times the replay shocks (1.186), full recalculation with convexity and collateral. That means US large cap equity down about 54%, the 10-year Treasury yield down about 102 bp, an investment loss of about \$2.16bn and a collateral call of about \$89m. If a new scenario has a lower DCOH than 160.3, the standard requires the reverse stress on that one instead.
   - The work **agrees**
5. Change since Q3: 2008-09 loss \$1,780m to \$1,825m, LTP loss 27.9% to 28.1%, DCOH 159 to 160, call \$73m to \$69m. 2022 loss \$1,312m to \$1,340m, LTP loss 19.9% to 20.0%, DCOH 176 to 177, collateral returned \$15m to \$10m.
   - The work **agrees**
6. AI-led collapse: shocks are the worker's own, all 20 stated. Expected direction: US\_TECH falls far more than US\_XTECH, weighted US large cap down 30% or more (or 30-year yield move of 150 bp or more), front-end yields fall most, spreads widen including LOAN, IG and ABSCMBS, EM equity falls hard, and swaps lose so collateral goes out. Worked example (US\_TECH -55, US\_XTECH -24, UST2 -150, UST30 -55, SW10 -100, SW30 -85, HY +650): loss \$1,412m (18.6%), LTP loss 21.8%, call \$37.8m, DCOH 173.1.
   - The work **agrees**
7. Disorderly long-end Treasury sell-off: shocks are the worker's own, all 20 stated. Expected direction: 30-year yield rises far more than the 2-year, equities fall with bonds, spreads widen, dollar flat or weaker, and swaps gain so the most that comes back is the \$10.2m already posted. Worked example (UST2 +60, UST10 +170, UST30 +200, SW30 +160, US\_TECH -33, US\_XTECH -24, DM\_FX +5): loss \$1,259m (16.5%), LTP loss 19.1%, DCOH 179.3, collateral returned \$10.2m.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
