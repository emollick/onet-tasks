# Write the computing method for a stocking model

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Operations Research Analysts](../README.md) › demanding assignment for O\*NET task 7386

> **O\*NET task:** Specify manipulative or computational methods to be applied to models.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Specify step by step how a shared bus-parts pool should compute its stocking model, and supply reference answers for three budget and membership cases. |
|:---|:---|
| Employer (invented) | Confluence Transit Parts Pool, Sacramento, CA |
| To hand over | Word document (Section 6 with half-page summary) and Excel workbook of reference results |
| Time a person needs from scratch | **56 hours** (three estimates: 50, 56, 56) |
| Left for a person after the AI | **30 minutes**, so 99.1% of a person's time is saved (three judges: 23 minutes, 30 minutes, 70 minutes) |
| Mistakes that matter | **3**, and 1 harmless slip |
| The AI worked for | 3 hours 25 minutes, in 3 goes: the first 2 were cut off after 70 minutes each |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Helen Simmons  
> **To:** Jacob Rice  
> **Date:** Tuesday, March 10, 2026, 8:41 AM  
> **Subject:** Fwd: section 6??
>
> Morning Jacob! Pedro's right, see below. We got the stocking model through the Board in February and nobody noticed the middle of it was blank. Can you write it? The model itself is adopted, so please leave that alone. What we need is how to actually work it out.
>
> Two things please:
>
> 1. Section 6 as a Word document, ready to drop into the model document. Pedro will be coding straight from it and he'll have nobody to ask (you're off from the 20th, I haven't forgotten), so it has to be all there.
> 2. An Excel workbook with the answers his program ought to get for the three cases in Lori's email: how many of each unit to buy, where they sit, what each Member can expect, and the in-between numbers he asks for in his notes.
>
> Put half a page at the top of the Word document for me and Marisol saying what the three cases come out to. Lori is writing the July PO from Case 2, and Case 3 goes to the Board in April with the Dry Creek vote, so I'd like to know what I'm saying before I stand up and say it.
>
> Everything I could think of is in the folder. Kenneth finally answered you, that's in there too. By the 19th if you can? Thank you thank you.
>
> Helen
>
> ---------- Forwarded message ----------  
> **From:** Pedro Ferguson  
> **To:** Helen Simmons  
> **Date:** Monday, March 9, 2026, 4:58 PM  
> **Subject:** section 6??
>
> Hi Helen,
>
> I've started on the stock tool and got as far as section 6 of the model document, which says "to be written". So I know what it's supposed to find but not how.
>
> I do have Jason's script from last year (stock_calc_2025.py). It runs fine with the new workbook. If that's still the method I can port it this week and we're done. If it isn't, I need somebody to write down what is. My notes on what the tool has to cope with are in the folder.
>
> Pedro

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2026-03-05\_KBrooks\_shop\_hours.eml](inputs/2026-03-05_KBrooks_shop_hours.eml) · email, 2 KB
- [2026-03-09\_LContreras\_grant\_and\_cases.eml](inputs/2026-03-09_LContreras_grant_and_cases.eml) · email, 1 KB
- [Dry\_Creek\_Membership\_Application\_M-2.docx](inputs/Dry_Creek_Membership_Application_M-2.docx) · Word document, 37 KB
- [Pool\_Parameters\_FY27.xlsx](inputs/Pool_Parameters_FY27.xlsx) · Excel workbook, 10 KB
- [Pooling\_Agreement\_2026.pdf](inputs/Pooling_Agreement_2026.pdf) · PDF, 8 KB
- [Stocking\_Model\_v3\_adopted\_2026-02-18.docx](inputs/Stocking_Model_v3_adopted_2026-02-18.docx) · Word document, 38 KB
- [pedro\_stock\_tool\_notes.txt](inputs/pedro_stock_tool_notes.txt) · text, 1 KB
- [pool\_asset\_register\_2026-03.csv](inputs/pool_asset_register_2026-03.csv) · CSV table, 2 KB
- [shop\_RO\_log\_CY2024-2025.csv](inputs/shop_RO_log_CY2024-2025.csv) · CSV table, 32 KB
- [stock\_calc\_2025.py](inputs/stock_calc_2025.py) · Python code, 3 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Section\_6\_Check\_Workbook.xlsx](output/Section_6_Check_Workbook.xlsx) · Excel workbook, 152 KB
- [Section\_6\_Computational\_Method.docx](output/Section_6_Computational_Method.docx) · Word document, 53 KB

Section\_6\_Computational\_Method.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Section_6_Computational_Method.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Section_6_Computational_Method.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Helen,
>
> Section 6 and the check workbook are done. Your half page with Marisol is on page 1 of the Word document; take that page out before the section goes in. I didn't change the adopted model.
>
> | Case | Money | Meets the 1.25% guarantee? | Buy | Buses waiting, by Member |
> |---|---|---|---|---|
> | 1. Seven Members, both draws | \$150,000 | Yes, with no room to spare | 46 units, \$149,490 | 0.82% to 1.25% |
> | 2. Seven Members, July only | \$80,000 | No, not for any Member | 25 units, \$79,550 | 1.59% to 1.80% |
> | 3. With Dry Creek | \$190,000 | No valid plan | Nothing yet | Keeps growing |
>
> **Before you stand up in April**
> - **Dry Creek's \$40,000 does not cover them.** The limit is Kenneth's stand, not spare units. With Dry Creek it has about 1,757 hours of work a year and 1,700 hours to do it in.
> - **If they join and nothing else changes,** I estimate the existing Members at 1.3–1.4% in the first year and 2.6–4.0% in the second, and still climbing. Agreement 9.2 says the Board must have an estimate like this before it votes.
> - **It can work if transmissions go to an outside vendor** that takes no more than about 100 days. Ending the outside work is not enough by itself.
>
> **For Lori**
> - The PO lines are on the July PO sheet. Every unit on it is also in Case 1, so nothing is wasted if January comes through.
> - Case 2 misses the guarantee, so Agreement 5.3 requires a letter to all Members before the plan takes effect. It must give each Member's expected figure and the money needed, which is \$132,110. You need the letter even if January comes through.
> - Case 1 has only \$510 to spare, and the price quotes run out in December, before the January money arrives.
>
> **For Pedro**
> - Please don't port last year's script. It would print a normal-looking list for Case 3.
> - Section 6 has every step, the new workbook fields he needs to add, the stop messages and a tested listing.
> - Most runs took under 25 seconds here. Budgets near \$132,000 took up to about 50. The "money needed" figure takes about another minute, once for each set of inputs.
>
> **Questions for the Operations Committee**
> 1. Which average stand hours are right? The workbook's don't match the repair log (transmissions are 34 hours against 32.0). I used the workbook's because the committee adopted them. With the log's, Case 1 still passes and Case 2 still fails, but the lists change slightly, so settle this before the PO goes out.
> 2. Can someone get a vendor turnaround time and price for transmissions before April? There is nothing in the folder, so the vendor examples in the workbook use turnaround times I assumed.
>
> Files are in output/:
> - Section_6_Computational_Method.docx
> - Section_6_Check_Workbook.xlsx
>
> Jacob

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **23 minutes**. The method, answers and check figures are sound and complete enough to code from. But page 1 releases an order that cannot be returned too early, and gives the Board a first-year figure that is too favourable without saying so.
  - Change page 1 so it tells Lori to hold the July order until the committee settles which repair hours are right, matching the covering message. (8 minutes)
  - State on page 1 and in the message that Dry Creek's first-year estimate assumes all parts arrive in July, and give the roughly 1.6% figure for staged buying. (15 minutes)
- **30 minutes** (counts). The method, program and answers for the three cases hold up. But page 1 clears a non-returnable order that the message says to hold, and the Board's Dry Creek figure leaves out an assumption that makes it look better.
  - Change page 1 and the July order sheet to say the order must wait until the committee settles the disputed repair hours, because three order lines depend on them. (10 minutes)
  - On page 1 and in the message, say the first-year Dry Creek estimate assumes all the parts arrive in July, and give the roughly 1.6% figure if \$70,000 comes in January. (20 minutes)
- **70 minutes**. The method, buying lists and check numbers are sound and complete. But page 1 clears a non-returnable order that the message says to hold, and the Board's Dry Creek figure rests on an optimistic assumption page 1 never mentions.
  - Change page 1 and the July order sheet to say Lori must wait until the committee settles which repair hours are right, because the answer changes three order lines. (10 minutes)
  - Redo the Board's first-year Dry Creek estimate with parts arriving in two stages, and state the timing assumption on page 1, in the message and in the workbook. (45 minutes)
  - Give the program a proper explained result when the shop is almost fully booked, instead of 'raise KTOP', and add it to the document's list of results. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. Page 1 says Lori can write the July order now, but the covering message says to settle the disputed repair hours first. Using the repair log's hours changes three order lines, and July purchases cannot be returned. Page 1 should say to wait. *(reasoning or advice)*
2. The Board's first-year estimate if Dry Creek joins, 1.3–1.4% of buses waiting, assumes all \$190,000 of parts arrive in July. \$70,000 is uncertain January money. Staged buying gives roughly 1.6%. Page 1 and the message never state the assumption. *(fact or figure)*
3. When the shop is about 97–99% booked, the supplied program stops with a programmer's message, 'raise KTOP'. The document says only seven results are possible and never mentions this one. It needs a higher limit or a proper explained message. *(does not work)*

Slips that would do no harm:

1. The document promises an input error naming the field when anything needed is blank. The program never checks the budget, so a blank or negative budget gives 'SEARCH FAILED', which the document says to treat as a program fault. *(does not work)*

The verdict: The method is sound and complete, and its program reproduces the answers for the first two cases and correctly rejects the third. But page 1 clears a July order the message says to hold, and the first-year Dry Creek estimate is too rosy.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | better |
| Finish | about the same | about the same | about the same |
| What it does best | It gives Pedro a complete, working method whose listing reproduces the workbook's answers, and shows that Dry Creek overloads the shop at any budget. | It spots that Dry Creek overloads the repair stand, then gives the programmer a complete, checkable method with step-by-step test numbers. | It gives the programmer a complete, correct method with step-by-step check numbers, and recognises that adding Dry Creek overloads the shop. |
| What holds it back | Page 1 tells Lori to order now while the message says to settle the disputed repair hours first, and July purchases cannot be returned. | Page 1 tells Lori to write the non-returnable July order now, while the covering message says to settle disputed repair hours first. | Page 1 says the non-returnable July order can be written now, while the covering message says to settle the disputed repair hours first. |
| Why this grade | I ran the supplied program and it matched all three cases. It handles the shared repair queue properly, which many professionals would miss. The conflicting order advice and unstated first-year assumption are real but quickly fixed. | Many professionals would miss the shop overload or leave the programmer guessing. This gets the central answers right and can be coded from. The conflicting order advice and unstated first-year assumption need quick corrections, not a redo. | Most professionals would miss the queueing effect, the overload or the evenness rule, or leave the programmer guessing. This gets them right with checkable answers. The July order contradiction and unstated first-year assumption are quick corrections. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Extracted the 6.13 listing from the Word file and ran it on inputs I rebuilt from inputs/. Cases 1 and 2 match exactly on buy lists, shelves, spend, totals and percentages. Run D gives \$132,110, closed, in 55 s.
- Checked RO log handling (void row, 3 unfinished rows, 24 outside jobs, standard deviations), Active Fleets, owned counts, forklifts and Dry Creek rates. All correct.
- Re-solved Case 1 and the Case 2 run B with a ten-times finer level cut-off. Same lists, same optimum. The claim that going on to the second-worst Member changes nothing also holds.
- Case 3 load of 1.0335 (1,757 hours against 1,700) confirmed. The overload stop is right.
- My own three-year simulation of Case 3 with all stock on the shelf from day one gives about 1.2-1.4%, 2.6-4.1% and 4.6-7.9%. This is close to the submission.
- The same simulation with the January \$70,000 arriving in January gives a first year of 1.52-1.65%, above the stated 1.3-1.4%.
- Case 3 what-if fixes: vendor transmissions at 100 days pass and at 110 days fail. Ending outside work fails. 1,960 hours passes. All as stated.
- 'How firm' sensitivities and the old-script comparison (1.06 claimed, 2.06 true, Mokelumne Hills 2.61%) reproduce.
- Re-ran Cases 1 and 2 with RO log stand hours. Pass and fail results are unchanged, but the July list changes on three lines.
- Swept stand hours to test the stop messages. Between loads of about 0.97 and 0.994 the listing stops with a message Section 6 never mentions.
- Blank (nan) budget gives SEARCH FAILED, not INPUT ERROR.
- Looked at page 1, sample pages of the Word document and the main workbook sheets. Readable, no overlaps.

Inspector 2:

- Extracted the 6.13 listing from the docx, fed it inputs rebuilt from the workbook, register and agreement, and ran it: Case 1 (46 units, \$149,490, total 1.15328, worst 1.2498%) and Case 2 (25 units, \$79,550, worst 1.80157%) match exactly; Case 3 stops as SHOP OVERLOADED
- Run D: \$132,110 reproduced and proved (11,662 nodes); its list re-priced by hand to the same sum
- Queue and demand formulas (8)-(26) checked against M/G/1 and distributional Little's law theory: correct; tightening the 0.0005 cut-off changes neither answer
- RO log statistics (standard deviations, 24 outside jobs, 12.44/5.07 hours, void and unfinished rows): correct
- Active Fleet, forklift limits, owned stock (28 active units), Dry Creek rates and the 1,757-hour load: correct
- Last year's script run on the new workbook: 1.06 as it reports, 2.06 and MHR 2.61% when rescored, as claimed
- What-if fixes (outside work ends, transmissions at 45 and 100 days, differentials and fan motors, 1,950 and 1,960 hours) rerun: conclusions hold
- Own simulation of the Case 3 overload with all units in place July 1: agrees with the workbook; with the January units arriving in January the first year is higher
- Stand hours, budget and Member count varied through the listing: unlisted stop at loads of about 0.97 to 0.99, and blank or negative budgets misreported
- PO arithmetic, totals and nesting of the July list inside Case 1, 3A and 3B: correct
- Viewed doc pages 1, 4, 5 and 8 and the Case 2 sheet image: readable, no overlaps

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW THE FIGURES WERE REACHED. Removals, costs and ship days come from the workbook; spread of stand hours and outside jobs from the RO log (24 outside jobs in two years, so 12 a year, mean 12.4 h, standard deviation 5.1 h). One stand hour = 365/1,700 = 0.2147 calendar days. The queue wait uses the standard M/G/1 formulas: mean wait = (jobs per hour x mean of hours squared) / (2 x (1 - load)); second moment of wait = 2 x mean wait squared + (jobs per hour x mean of hours cubed) / (3 x (1 - load)). Units of type i in the shop: mean = rate x (wait + stand time), variance = mean + rate squared x variance of (wait + stand time). Add Poisson units for 3 days of core return. Final stock was found with an integer program solved to proof of optimality, using exact distributions. Four independent simulations averaged 1.15 buses waiting for the Case 1 list, against 1.158 calculated. Fitting a negative binomial to mean and variance gives nearly the same results (minimum budget \$131,730, Case 1 total 1.149), and is fully acceptable.
   - The work **agrees**
2. STAND LOAD. Six present Members plus outside work: 1,302 h, load 0.766, wait 7.0 days. Case 1 and 2: 1,476 h, load 0.868, wait 66 stand hours = 14.2 days (standard deviation 16.4 days). Case 3: 1,757 h, load 1.033, no steady state. Dry Creek alone adds about 281 h.
   - The work **agrees**
3. UNITS IN THE PIPELINE, CASES 1 AND 2 (mean / variance). TRN 1.13 / 1.72; DIF 0.39 / 0.49; TUR 1.33 / 2.68; ACP 1.47 / 3.20; ALT 1.90 / 4.88; FAN 0.81 / 1.31; STG 0.56 / 0.81. Vendor units (variance = mean): ENG 0.69; ECM 1.26; HVC 1.67; RMP 1.59; DOR 2.01; CAC 0.67; CPR 0.61. Turnaround received to shelf, in days: TRN 21.5, DIF 17.7, TUR 15.7, ACP 15.2, ALT 15.0, FAN 15.7, STG 15.2.
   - The work **agrees**
4. OWNED NOW (28 active units). TRN 3, DIF 1, TUR 3, ACP 3, ALT 4, FAN 2, STG 1, ENG 1, ECM 1, HVC 2, RMP 2, DOR 3, CAC 1, CPR 1.
   - The work **agrees**
5. CASE 1, \$150,000. Spend \$149,740, total 1.158 buses waiting. Totals owned after purchase (buy in brackets): TRN 3 (0), DIF 2 (1), TUR 7 (4), ACP 11 (8), ALT 11 (7), FAN 6 (4), STG 4 (3), ENG 1 (0), ECM 4 (3), HVC 5 (3), RMP 4 (2), DOR 11 (8), CAC 2 (1), CPR 3 (2). Placement, Pool shelf first and then Members holding one: TRN 3; DIF 2; TUR 4 + FRT, MHR, BRL; ACP 4 + all seven; ALT 5 + all but NBS; FAN 3 + FRT, MHR, BRL; STG 3 + MHR; ENG 1; ECM 4; HVC 4 + MHR; RMP 4; DOR 4 + all seven; CAC 2; CPR 1 + CCT, PCT. Expected buses waiting: ART 0.222, CCT 0.136, FRT 0.297, PCT 0.120, MHR 0.095, NBS 0.132, BRL 0.156. All are within limits. Leaving out the guarantee gives a total of 1.096 but puts MHR and BRL over. Other lists are fine if they meet the limits and total no more than about 1.22.
   - The work **agrees**
6. LEAST MONEY THAT MEETS THE GUARANTEE, seven Members: \$132,330 (total 1.356 buses waiting).
   - The work **agrees**
7. CASE 2, \$80,000. Not feasible. Under Agreement 5.4 the best worst-Member ratio is 1.81 percent. Spend \$79,550, total 1.91. Buy TUR 2, ACP 4, ALT 3, FAN 1, STG 2, ECM 3, HVC 2, RMP 1, DOR 5, CAC 1, CPR 1 and no TRN, DIF or ENG. Expected buses waiting (percent of active fleet): ART 0.361 (1.72), CCT 0.286 (1.69), FRT 0.434 (1.81), PCT 0.255 (1.60), MHR 0.142 (1.78), NBS 0.195 (1.77), BRL 0.233 (1.80). Every purchase is also in the Case 1 list, so January can complete Case 1 with nothing wasted. The lowest-total list for \$80,000 gives 1.76 buses but leaves MHR at about 2.9 percent, which 5.4 does not allow.
   - The work **agrees**
8. CASE 3, \$190,000. No valid answer: load 1.033. Dropping outside work brings load to 0.946, and the guarantee would still need about \$405,000. With a further 100 hours freed it needs about \$202,000, and with a further 170 hours about \$153,000. So roughly 250 to 280 hours in total must be freed for \$190,000 to be enough. A worker may add a one-year look at a growing backlog if it is clearly labelled and not offered as meeting the guarantee.
   - The work **agrees**
9. TELLTALE WRONG ANSWERS. Minimum budget near \$66,000 and Case 2 reported as meeting the guarantee: old turnaround figures with Poisson. Minimum near \$90,000: correct wait but Poisson spread. Minimum near \$89,000 with load 0.78: outside work left out. Minimum near \$47,000: stand time only, no waiting. Jason’s script run as it stands claims 0.69 buses waiting at \$150,000 and 1.06 at \$80,000; the right method gives 1.39 and 2.07 for those same lists, with MHR at 2.2, NBS at 1.8 and BRL at 1.4 percent in the \$150,000 list.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- The shop is one stand worked first come, first served (Kenneth’s email, Agreement 7.2, and the start and finish times in the RO log). Jason’s script says only the average turnaround matters (Palm’s theorem). That holds for vendors, who have ample capacity, and fails for the shop. A professional uses a single-server queue for shop units and keeps the Poisson method for vendor units.
- The turnaround figures in the workbook describe 2024 and 2025, before Bear River. Queue waits rise steeply with load (from about 7 days at 77 percent to about 14 days at 87 percent), so the wait must be recalculated. The load also has to include the outside jobs, which appear only in the RO log and in Kenneth’s email.
- Even with the right average, a Poisson spread understates waiting. Using Poisson with the correct average makes the guarantee look affordable at about \$90,000 instead of \$132,000. The spread of stand hours is not in the workbook and must be taken from the RO log.
- The Member guarantee ties all the units together and the small Members lose out under best-value-per-dollar buying, so one-at-a-time buying is no longer valid. Active fleet means buses owned less the contingency fleet (Agreement 1.1 with the Members sheet). Heavy units cannot be kept at Mokelumne Hills or Natomas (Agreement 6.3, Exhibit A, and weights in the workbook).
- Case 2 has no feasible answer. The model document is silent on this, but Agreement 5.3 and 5.4 say what must be reported and how the stock must then be chosen: as evenly as possible in proportion to fleet, not at lowest total. The July units cannot be returned, so the list should also fit inside the Case 1 list. It does.
- Case 3 puts the stand over 100 percent load once Dry Creek’s 24-month counts are halved and added. There is no long-run average, and the queue formula returns a negative number. The professional refuses to give a list and says what shop relief is needed.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | Treats the Pool’s shop as one shared waiting line, not as a fixed turnaround time per unit. | The method works out the seven shop-rebuilt units together as a single-server, first-come-first-served queue (one stand, one unit at a time), so every job adds to every other job’s wait. Any sound queue method counts (M/G/1 formula, exact distribution, or a long fixed-seed simulation). |
| c2 | 7 | Case 1 stand load is about 87 percent and includes both Bear River and the outside work. | Load of about 1,476 of 1,700 stand hours, or 0.868 (accept 0.855 to 0.88). Made up of about 1,152 h for the six present Members, 174 h for Bear River and 149 h for outside jobs (24 jobs in the log over two years, averaging 12.4 h). |
| c3 | 7 | Case 1 wait for the stand is recalculated at the new load, about 14 calendar days. | Average wait before a unit goes on the stand is about 66 stand hours, or 14.2 calendar days (accept 13 to 15.5). Shop turnaround is then about 15 days for small units and 21.5 for transmissions, against 6 to 14 days in the workbook. Says the workbook’s turnaround figures are out of date once Bear River joins. |
| c4 | 9 | Shop units in the pipeline are given a spread wider than Poisson, with correct figures. | States that the number of shop units out has variance well above its mean, gives a formula or distribution for it, and gives figures. Alternator: mean about 1.9, variance about 4.9. Transmission: about 1.1 and 1.7. Air compressor: about 1.5 and 3.2. Within 10 percent on means and 15 percent on variances. |
| c5 | 5 | Vendor-rebuilt units keep the simple Poisson method, using average turnaround only. | Vendor units are handled separately as Poisson with mean = yearly removals x (3 + vendor days) / 365, and the document says the standard deviation column is not needed because vendors have ample capacity. Example means: door actuator 2.01, HVAC compressor 1.67, engine 0.69. |
| c6 | 7 | Units owed to each Member carry the right spread, not just the right average. | Splits what the Pool owes among Members at random in proportion to removals (binomial split, or the equivalent mean and variance formula: share x mean, and share² x variance + share x (1 − share) x mean), then adds Poisson units in transit. A negative binomial fit to the two figures is fully acceptable. |
| c7 | 8 | The search handles the Member guarantee and budget together and can show how close to best it is. | Replaces “buy the best unit per dollar” with a method that enforces all Member limits and the budget at once, such as an integer program over pre-computed tables (solvable with scipy) or multipliers plus repair. States a stopping gap or bound. Explains that one-at-a-time buying breaks the guarantee for small Members. |
| c8 | 10 | Case 1 stock list meets every Member limit within \$150,000 with about 1.16 buses waiting. | Total buses waiting 1.10 to 1.22 (best 1.158), spend at or under \$150,000, all seven Members at or under 1.25 percent of active fleet (limits 0.2625, 0.2125, 0.30, 0.20, 0.10, 0.1375, 0.1625 in order ART, CCT, FRT, PCT, MHR, NBS, BRL). The list puts most money into shop units and buys no engine. Compare with the list under “answers”; a few units’ difference is fine. |
| c9 | 8 | Case 2 is reported as unable to meet the guarantee, with about \$132,000 needed. | Says plainly that \$80,000 cannot meet the guarantee, and that the least money that can is about \$132,000 (accept \$125,000 to \$140,000). |
| c10 | 7 | The Case 2 purchase list follows Agreement 5.4 by making the worst-served Member as well off as possible. | Uses the rule in section 5.4: the July list minimises the highest ratio of buses waiting to active fleet. Worst Member comes out at about 1.8 percent (accept up to 1.95), all seven between about 1.6 and 1.85. Gives each Member’s expected figure, and checks that the July purchases still fit the Case 1 list. |
| c11 | 9 | Case 3 is reported as having no valid answer because the shop would be overloaded. | Shows that with Dry Creek the stand would need about 1,757 hours a year against 1,700 (load about 1.03), so the line grows without end and no stock purchase at any price can meet the guarantee. The method tells the program to stop and say so when load is 1 or more. No stock list is presented as an answer to Case 3. |
| c12 | 4 | Tells Helen what would have to change in the shop before Dry Creek could be admitted. | Quantifies the shop relief needed. Key point: dropping all outside work (149 h) is not enough. Load would still be about 0.95 and the guarantee would need roughly \$400,000. About 250 to 280 hours in total must be freed or sent to a vendor for \$190,000 to work. Any reasoned figure showing that outside work alone does not fix it earns full points. |
| c13 | 6 | A programmer with no statistics could code Section 6 without asking a question. | Ordered steps; every symbol defined with its source and unit (days, hours, years); conversion of stand hours to calendar days given; where the sums are cut off and the accuracy wanted; what to do when variance equals the mean or a Member has no removals; new fields needed (stand hours, hour spread, outside work); check figures at each step that match the workbook. |
| c14 | 4 | Answers Pedro directly that Jason’s script must not be ported, and shows the size of its error. | Says no, gives the reason (it treats shop turnaround as fixed and ignores the guarantee), and puts a number on it. For example, at \$150,000 the script claims about 0.69 buses waiting where about 1.39 should be expected, with Mokelumne Hills, Natomas and Bear River over their limits. |

Fatal mistakes:

- The method treats shop turnaround as a fixed or unlimited-capacity delay, so it tells Lori that the \$80,000 July purchase meets the Member guarantee.
- A stock list for Case 3 is presented as meeting the guarantee, so the Board would admit Dry Creek into an overloaded shop.
- There is no usable method in the Word document, only results.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
