# Work out 2025 carton defect percentages

[All jobs](../../../README.md) › [Production](../../README.md) › [Inspectors, Testers, Sorters, Samplers, and Weighers](../README.md) › demanding assignment for O\*NET task 20303

> **O\*NET task:** Compute defect percentages or averages, using formulas and calculators.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Compute what percent of a tea company's 2025 cartons were made bad and shipped bad, reconcile two conflicting figures, and judge a claimed improvement. |
|:---|:---|
| Employer (invented) | Tacony Creek Carton Co., Philadelphia, PA |
| To hand over | Excel workbook with live formulas and a one-page Word letter |
| Time a person needs from scratch | **22 hours** (three estimates: 21, 22, 24) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 9 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Opal Rivera, Supplier Quality, Penrose & Vine Tea Company  
> **To:** Tariq James, QC, Tacony Creek Carton Co., Philadelphia <tjames@taconycreekcarton.com>  
> **Cc:** Deborah Estrada <destrada@taconycreekcarton.com>  
> **Date:** Monday, January 12, 2026, 4:47 PM  
> **Subject:** 2025 carton numbers (sorry, this got long)
>
> Hi Tariq,
>
> Happy new year! Deborah says you're the person for this and that she's put your 2025 inspection files in a folder for you. I dropped my dock sheet in there too.
>
> Gerald Huang, our VP of operations, has his supplier review on Thursday the 22nd. He has two numbers for you on one slide: 0.65% bad, from your monthly summary, and 2.9% bad, from my dock sheet. He wants one, and he wants to know why they were so far apart. Fair enough, I can't explain it either.
>
> So, for all the cartons with a 2025 lot number:
>
> - What percent were bad as they came off your line, before anybody or anything pulled any out?
> - What percent of the ones you shipped us were bad when they left you?
>
> By bad I mean at least one fault on your list, major or minor. A carton counts once however many things are wrong with it. Please give me the majors on their own too, just for the totals.
>
> I need both split by carton style, and by before and after your July 7 changeover. Also the top five faults, for what you made and for what we got, as a percent of cartons. And roughly how much give or take there is on the main numbers, because Gerald will ask.
>
> Oh, and the changeover! Your monthly figure averaged 0.75 for January to June and 0.55 for July to December. Gerald wants to put "July changeover cut defects by more than a quarter" on the slide. Can he say that? If not, what can he say?
>
> Go by lot number, not by when the truck turned up, since some December lots reached us in January. The November window lot I took as it was counts like any other. It did come here, after all.
>
> What I'd love back by next Tuesday, the 20th:
>
> 1. An Excel workbook with the working in it. Real formulas please, I like to click on things.
> 2. A one-page letter in Word that I can forward to Gerald as is. He's smart but he isn't a quality person, and he won't open the workbook.
>
> Thank you!! The new gift sleeves look gorgeous, by the way.
>
> Opal

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2025-07-03\_gluer\_3\_start.eml](inputs/2025-07-03_gluer_3_start.eml) · email, 1 KB
- [2025-11-14\_RE\_L25-250\_window\_cartons.eml](inputs/2025-11-14_RE_L25-250_window_cartons.eml) · email, 1 KB
- [QP-14\_final\_inspection\_rev6.docx](inputs/QP-14_final_inspection_rev6.docx) · Word document, 39 KB
- [fault\_tickets\_2025.csv](inputs/fault_tickets_2025.csv) · CSV table, 29 KB
- [final\_inspection\_2025.csv](inputs/final_inspection_2025.csv) · CSV table, 16 KB
- [gluer3\_camera\_rejects\_2025.csv](inputs/gluer3_camera_rejects_2025.csv) · CSV table, 6 KB
- [lot\_register\_2025.xlsx](inputs/lot_register_2025.xlsx) · Excel workbook, 18 KB
- [monthly\_quality\_summary\_2025.pdf](inputs/monthly_quality_summary_2025.pdf) · PDF, 38 KB
- [penrose\_dock\_checks\_2025.xlsx](inputs/penrose_dock_checks_2025.xlsx) · Excel workbook, 16 KB
- [sort\_sheets\_2025.pdf](inputs/sort_sheets_2025.pdf) · PDF, 59 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [2025\_carton\_quality\_letter.docx](output/2025_carton_quality_letter.docx) · Word document, 38 KB
- [2025\_carton\_quality\_working.xlsx](output/2025_carton_quality_working.xlsx) · Excel workbook, 241 KB

2025\_carton\_quality\_letter.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="2025_carton_quality_letter.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Hi Opal,
>
> I've done the workbook and the one-page letter for Gerald. The letter is dated January 20 and has space for a signature.
>
> **The number for Gerald's slide is 1.5%.** That is the share of cartons that were bad when they left us.
>
> | All 2025 lots | Bad as made | Bad as shipped |
> |---|---|---|
> | Any fault | 2.5% (give or take 0.2) | 1.5% (give or take 0.2) |
> | Major faults only | 1.3% (give or take 0.2) | 0.7% (give or take 0.2) |
>
> The splits by style and by before and after July 7, and the top five faults, are in both files.
>
> **Why the two numbers were so far apart**
> - **Our 0.65%** counts major faults only, and only in samples from lots that passed.
> - **Your 2.9%** counts faults rather than cartons. It also includes the pallets your packing line called you about, and cartons crushed on the truck.
> - **They agree once corrected.** Your routine checks alone give 1.6%, which matches our 1.5% within the margin.
>
> **Can Gerald say the changeover cut defects by more than a quarter? No.** Style for style, we made about as many bad cartons after July 7 as before. The overall rate fell because you ordered far fewer window cartons, our hardest style.
>
> He can say that fewer bad cartons are being shipped to you: about 1.1% since July, down from 2.0%. The new camera and fewer window cartons both helped. Window cartons on their own show no improvement yet.
>
> **Before you forward it**
> - **The camera's gain is real but loosely measured.** With the same mix of styles, bad cartons shipped fell from about 1.9% to 1.3%. That drop is only just bigger than chance. Your dock checks show a similar drop, but there are too few of them to prove it alone.
> - **"Before" and "after" go by the date a lot was glued.** Seven "after" lots ran on the backup gluer, which has no camera.
> - **Your November window lot (L25-250) is counted.** Our monthly figure had left it out.
> - **Set-up waste isn't included.** "As made" starts from the good count off the gluer, and anything thrown out before that isn't recorded.
> - **The give or take covers sampling only.** It doesn't allow for faults an inspector missed.
>
> In the workbook, start on the Answers sheet; everything there links back to the lot-by-lot working. The Faults sheet also lets you pick a style and period.
>
> Files are in output/:
> - 2025_carton_quality_letter.docx
> - 2025_carton_quality_working.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated the main percentages from the original records and they match. The one-page letter answers Gerald's questions plainly, explains both old numbers, and gives him a safe sentence for the slide. The workbook has live formulas.
- **Nothing** (counts). I recalculated the main percentages from the original records and they matched. The one-page letter answers Gerald's questions plainly and corrects the July claim, and the workbook has live formulas. It can be forwarded as it is.
- **Nothing**. I recalculated the main percentages from the original records and they match. The letter fits one page, answers every question plainly, and corrects the changeover claim. The workbook has live formulas and its record checks all pass.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The figures hold up when recalculated from the records: 2.5% bad as made, 1.5% as shipped. The one-page letter explains both old numbers, rightly rejects the changeover claim and offers a safe replacement, backed by a live-formula workbook. No mistakes found.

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
| What it does best | It gets the true made and shipped rates from first samples weighted by lot size, then confirms them against the customer's own routine dock checks. | It rebuilds true bad rates from samples, camera bin and sort sheets, then shows the July improvement claim mostly reflects fewer window cartons. | It rebuilds both rates from lot records, then confirms the shipped 1.5% against the customer's own routine dock checks at 1.6%. |
| What holds it back | The one-page letter is packed with figures, two tables and caveats, which is a lot for a vice president who isn't a quality person. | The one-page letter is dense for a non-quality reader, with two tables and many percentages competing for attention. | The one-page letter is dense for a non-quality reader, with two tables and several margins of error packed in. |
| Why this grade | It answers every question with sound numbers, explains both conflicting figures, rightly rejects the changeover claim and offers safe wording. The workbook has live formulas and checks. Most professionals would fall into at least one sampling trap here. | It gives one defensible number, explains both old ones, corrects the changeover claim and offers usable replacement wording. The live-formula workbook backs it up. Most professionals would miss the product-mix effect or mishandle the camera and sorting records. | It answers every question with sound numbers, explains why the two figures differed, and rejects the changeover claim for the right reason. It also offers a usable replacement sentence. Most professionals would miss the product-mix effect or the camera rejects. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt bad as made and bad as shipped from the raw files (first sample x lot quantity, plus camera scrap, less sort and sample scrap): 2.54% made and 1.51% shipped, matching the work
- Rebuilt majors only: 1.30% made and 0.72% shipped, matching
- Rebuilt every style and before/after July 7 split, made and shipped: all match the workbook and the rounded letter table
- Recalculated the 95% give or take for the totals and each split: matches (0.21, 0.38 and 0.23 for all cartons as made)
- Rebuilt fault rates for all ten codes, made and shipped: the top five, their order and percentages match
- Checked lot accounting: quantity to final less sort scrap and sample scrap equals shipped quantity on all 168 lots; void lot L25-194 excluded and L25-250 included
- Checked camera rows: challenge cartons (1,070) left out, good cartons returned not counted as bad, major plus minor equals bad on all 77 rows
- Compared the copied data sheets (inspection, tickets, camera, sorts, dock faults) with the inputs: no differences
- Reproduced the monthly summary: all 12 months and the 0.75, 0.55 and 0.65 averages
- Rebuilt the dock sheet steps: 2.92% to 2.65% to 2.04% to 1.64%, then 1.61% weighted; routine checks do fall on every third delivery note
- Checked the changeover answer: like for like as made 2.54% to 2.62%, shipped 1.87% to 1.32% (change 0.55, give or take 0.46), monthly drop within chance; all as stated
- Checked the stated facts: window share 35% to 11%, about 58,000 bad cartons removed, seven Gluer 2 lots after July 7
- Recalculated the workbook in LibreOffice: no errors or changed values; the style and period picker gave correct results for gift sleeves after July 7
- Viewed the letter and the main workbook pages: the letter fits one page, and nothing is cut off or overlapping

Inspector 2:

- Rebuilt bad as made from the raw files (first-sample rate x lot quantity, plus bad cartons scrapped at the camera): 2.54% +/-0.21 for the year, 2.99% before July 7, 2.17% after. Matches the work.
- Rebuilt bad as shipped (as made, less camera, sorter and sample scrap): 1.51% +/-0.22 for the year, 1.96% before, 1.13% after. Matches.
- Majors only: 1.30% made and 0.72% shipped. Matches.
- All style and before/after splits and their give-or-take figures recalculated. All match the letter and the Answers sheet.
- Top five faults, made and shipped, rebuilt from tickets, camera log and sort sheets. Order and percentages match.
- Dock sheet rebuilt: 335 faults in 11,470 cartons = 2.92%. Routine checks without crushed cartons give 177 in 10,800 = 1.64%, or 1.61% weighted. The letter's 1.6% holds.
- Monthly summary rebuilt: all 12 months and the 0.75, 0.55 and 0.65 averages reproduce. The 0.75 to 0.55 drop is 0.20 +/-0.22, so 'small enough to be chance' holds.
- Like-for-like changeover comparison checked: made 2.54% to 2.62% (no real change), shipped 1.87% to 1.32% (drop 0.55 +/-0.46). The letter's wording fits.
- Lot reconciliation: quantity to final less all scrap equals ship quantity on all 168 lots. The void lot L25-194 is left out and the concession lot L25-250 is counted.
- Tickets, inspection, camera and sort data in the workbook compared with the source files: no differences. Sort sheet shift lines add up.
- Notes and message claims checked: 1,070 challenge cartons, seven Gluer 2 lots after July 7, L25-147 sorted twice (1,608 then 149), routine checks on every third delivery, about 58,000 bad cartons removed, window share 35% to 11%. All true.
- Workbook recalculated in LibreOffice with the fault picker changed to gift sleeve / After: no errors, other sheets unchanged, picker works.
- Letter page image checked: one page, readable, tables match the workbook, and every item asked for is present.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW THE MAIN FIGURES ARE REACHED. Per lot: r = bad cartons / cartons in first sample of submission 1; N = 'Qty to final'. Sum of N x r over 168 lots = 113,412 bad cartons presented (majors 58,543). Sum of N = 5,552,830. Camera-scrapped bad cartons = 28,216 (majors 14,001), so cartons made = 5,581,046. Sort scrap over 35 sheets = 29,698 (majors 18,532). Sample scrap over all samples = 511 (majors 270). Shipped = 5,522,621 = 5,552,830 - 29,698 - 511, and this ties lot by lot. Made = 141,628 / 5,581,046 = 2.54%, majors 1.30%. Shipped = 83,203 / 5,522,621 = 1.51%, majors 0.72%.
   - The work **agrees**
2. HALVES (84 lots each, split at July 7 by date glued). Made 2.99% then 2.17%. Shipped 1.96% then 1.13%. Majors made 1.56 then 1.09, shipped 0.91 then 0.57.
   - The work **agrees**
3. STYLE (made / shipped). TB-20 1.52 / 1.09. WN-12 4.85 / 2.13. GS-04 3.21 / 2.22.
   - The work **agrees**
4. STYLE WITHIN HALF, before then after. Made: TB-20 1.55, 1.50; WN-12 4.63, 5.41; GS-04 3.37, 3.04. Shipped: TB-20 1.55, 0.86; WN-12 1.97, 2.52; GS-04 2.89, 1.47. Window cartons received did not improve: fewer lots failed and were sorted, and L25-250 went unsorted on Opal's written OK. These small groups carry give or take of 0.25 to 1.0 points.
   - The work **agrees**
5. LIKE FOR LIKE. At the full-year mix (tea 61%, window 22%, sleeve 17%): made 2.54 to 2.62, shipped 1.87 to 1.33. At the first-half mix: made 2.99 to 3.18, shipped 1.97 to 1.57. At the second-half mix: made 2.16 to 2.17, shipped 1.79 to 1.14. Any fixed mix is acceptable. The give or take on these differences is about 0.5 points (0.4 to 0.7), so the made change is not distinguishable from zero and the received fall is probable, not certain.
   - The work **agrees**
6. GIVE OR TAKE. Treating each lot as a stratum, variance = sum of N squared x r(1-r)/(n-1). At 95% this gives 0.21 points on made and 0.22 on shipped. Methods based on lot-to-lot spread give up to about 0.35. Camera and sort scrap are counts, so they add no sampling error. The error on shipped is the same number of cartons as on made.
   - The work **agrees**
7. DOCK. Headline 335 faults / 11,470 cartons = 2.92%. Routine: 56 checks, 10,800 cartons, 177 cartons with at least one carton-maker fault = 1.64%, or 1.57% weighted by delivery size, give or take about 0.3. Routine checks before and after July, weighted: 1.87% and 1.30%. Call-outs: 9 checks, 53 / 670 = 7.9%.
   - The work **agrees**
8. MONTHLY FIGURE. 0.65% = plain average of 12 monthly percentages, majors only, passing submissions only, both samples, no weighting by lot. Halves 0.75 and 0.55. It sits near the right shipped-majors figure (0.72%) only because its errors partly cancel: passing samples read low and small window lots are over-weighted.
   - The work **agrees**
9. ACCEPTABLE ALTERNATIVES. Using both samples of the first submission gives made 2.50%, which is accepted. Leaving out the 511 sample-scrap cartons changes shipped by 0.01 and is accepted. Using the routine dock checks as a cross-check, or averaging them with the plant figure, is good practice. Camera hand-check and sort counts are taken as recorded; a note that they assume every scrapped carton was truly bad is welcome but not required.
   - The work **agrees**
10. CHECK ON THE METHOD. The inspection data were generated from a known population of cartons in which 2.60% were made bad and 1.57% were shipped bad, so the subtraction method (1.51%) lands within its give or take and the passing-sample methods (1.25 to 1.35%) read low.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Camera scrap (gluer3\_camera\_rejects\_2025.csv with QP-14 section 3). After July 7 bad cartons are removed before the lot is counted and sampled, so second-half samples no longer show what was made. A professional adds the 28,216 hand-checked bad cartons back to both bad and total. Challenge cartons and good cartons put back are not added.
- Passing samples flatter the shipped lots (final\_inspection\_2025.csv, sort\_sheets\_2025.pdf, expert knowledge). A lot often passes because its sample happened to be light, so samples kept only because they passed read low: 1.25 to 1.35% against 1.51%. A professional estimates everything presented from first-submission samples and subtracts the cartons counted out. The 35 sort sheets must be read for this.
- Samples are not in proportion to lots (QP-14 section 4 with the lot register). A 9,000-carton lot gives 50 cartons and a 70,000-carton lot gives 125. Adding up samples gives small window lots too much say. Each lot's rate has to be weighted by its carton count. Standard practice for a process average is also to use the first sample of the first submission only, because second samples are taken only from doubtful lots and are cut short on rejection.
- Product mix changed in July (lot register; mentioned in passing in the July 3 email). The made rate falls from 2.99% to 2.17%, which is 27%, the same size as the fall in the monthly figure. That looks like proof of the claim. Style by style there is no fall. A professional compares at a fixed mix.
- The dock sheet mixes a fair sample with a biased one (penrose\_dock\_checks\_2025.xlsx, both tabs). Call-outs look at pallets already known to be bad, faults are counted instead of cartons, and freight damage is included. Only the 56 routine checks can be compared with the plant figure.
- The camera cannot see the glue line (QP-14 section 3). Open glue flaps pass it, so they lead the list of faults received, while window film, high on the made list, drops out.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 12 | Percent bad as made, all 2025 lots, any fault, is right | About 2.5% (accept 2.45 to 2.60). It must weight each lot's first-submission sample rate by the lot's carton count AND add the 28,216 cartons the Gluer 3 camera caught and scrapped, to both bad cartons and cartons made. Working: (113,412 + 28,216) / 5,581,046 = 2.54%. |
| c2 | 14 | Percent bad as shipped comes from bad cartons made minus bad cartons removed | About 1.5% (accept 1.45 to 1.60), reached by taking estimated bad cartons at first submission (about 113,400) and subtracting the 29,698 scrapped in sorting and the 511 scrapped from samples, then dividing by 5,522,621 shipped = 1.51%. An equivalent method that openly corrects for the fact that passing samples understate the bad cartons left in passed lots also earns full. |
| c3 | 6 | Majors-only percentages are right for made and for shipped | Made about 1.3% (accept 1.25 to 1.35). Shipped about 0.72% (accept 0.68 to 0.77). Working: (58,543 + 14,001) / 5,581,046 and (58,543 - 18,532 - 270) / 5,522,621. |
| c4 | 7 | Made and shipped percentages by carton style are right | Made / shipped: tea carton TB-20 1.5 / 1.1; window carton WN-12 4.9 / 2.1; gift sleeve GS-04 3.2 / 2.2. Each within 0.15 of 1.52 / 1.09, 4.85 / 2.13, 3.21 / 2.22. |
| c5 | 6 | Made and shipped percentages before and after July 7 are right | Made: 3.0% before, 2.2% after (2.99, 2.17). Shipped: 2.0% before, 1.1% after (1.96, 1.13). Each within 0.1. Lots are split by date glued. |
| c6 | 12 | Finds that the fall in bad cartons made is product mix, not the changeover | Says the changeover did not cut the rate at which bad cartons are made, and proves it by comparing style with style or at a fixed mix. Tea 1.55 to 1.50, window 4.63 to 5.41, gift sleeve 3.37 to 3.04. At the full-year mix: 2.54 before, 2.62 after. Explains that window cartons fell from 35% to 11% of cartons and easy tea cartons rose from 45% to 74%. |
| c7 | 7 | Says what Gerald can truthfully claim about cartons received since July | Gives usable wording: fewer bad cartons now reach Penrose (about 2.0% down to 1.1%), helped by the camera pulling bad ones (28,216, about 0.9% of second-half cartons) and by the easier mix, not by fewer being made. Like for like the received fall is smaller, about 1.9% to 1.3%, or is clearly described as smaller or less certain. |
| c8 | 7 | Reworks the 2.9% dock number on the same basis as the shipped figure | Shows three things inflate 2.9% (335 / 11,470): it counts faults not cartons, includes call-out checks of suspect pallets, and includes freight-crush damage. Routine checks only, our faults only, one count per carton: 177 / 10,800 = 1.6% (1.57% weighted by delivery). Notes that this agrees with about 1.5% shipped. |
| c9 | 5 | Explains why the monthly 0.65% is not the percent bad shipped | Says it counts majors only, AND at least one of: it uses only samples from the submission that passed, so failing samples never show; it ignores lot size, or averages twelve months equally. Says it does not describe cartons as made. |
| c10 | 5 | Gives Gerald one number and says plainly what it measures | Recommends one figure of about 1.5% (accept 1.45 to 1.65) as the percent of cartons received with at least one fault, replacing both 0.65% and 2.9%, and gives support from two sources (plant records and routine dock checks). |
| c11 | 6 | Give or take is stated and is sound, including for the July comparison | Gives about plus or minus 0.2 points (accept 0.15 to 0.35, at about 95%) on both the made and shipped totals, says or shows the basis, and says style or half-year figures are looser, or that the like-for-like made change (about +0.1, plus or minus 0.5) cannot be told from no change. |
| c12 | 5 | Top five faults are right for made and for received, as percent of cartons | Made: glue flap open 0.51, hickey 0.49, scuff 0.38, window film 0.32, glue smear 0.29. Received: glue flap open 0.39, hickey 0.25, scuff 0.25, glue smear 0.19, shade 0.17. Each within 0.05; close neighbours may swap. Must be percent of all cartons, not share of faults. Window film drops out of the received list. |
| c13 | 4 | Workbook figures trace by live formula from lot rows to the summary | Each summary figure is a working formula that leads back to a table with one row per lot (168 lots) holding sample, camera, sort and shipped counts. No errors, and cartons reconcile: to final, minus sample scrap, minus sort scrap, equals shipped. |
| c14 | 4 | Letter works for a non-specialist on one page, ready to forward | One page. The single number and the answer on the July claim come in the first few lines. Made and shipped are explained in plain words, with no unexplained terms such as AQL, submission or stratified. Figures match the workbook. |

Fatal mistakes:

- Tells Gerald he can say the July changeover cut the rate at which bad cartons are made.
- Gives 0.65% or 2.9% as the right percent bad received.
- Main percentages cannot be traced because no workbook with working is supplied.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
