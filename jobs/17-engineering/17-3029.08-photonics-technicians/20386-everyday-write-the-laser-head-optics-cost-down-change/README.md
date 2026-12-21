# Write the laser head optics cost-down change request

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Photonics Technicians](../README.md) › everyday assignment for O\*NET task 20386

> **O\*NET task:** Recommend optical or optic equipment design or material changes to reduce costs or processing times.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Choose cheaper optics and faster bonding for a laser inspection head, then complete the engineering change request and a supporting cost and optical budget workbook. |
|:---|:---|
| Employer (invented) | Kent Creek Inspection Systems, Inc., Rockford, IL |
| To hand over | Completed engineering change request (Word) and supporting Excel workbook |
| Time a person needs from scratch | **11 hours** (three estimates: 10, 11, 12) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Judges from other companies say | GPT-6.1 Terra: nothing; Gemini 4 Hydrogen: nothing; Muse Ember: nothing; DeepSeek V4.1 Flash: 20 minutes |
| Mistakes that matter | **0**, and 2 harmless slips |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#lph-220-costdown** (Tuesday, September 15, 2026)
>
> **Keisha Lawrence, 8:14 AM**  
> Morning Emeka! I hope the weekend was good to you. Could you write up the LPH-220 optics cost-down as a change request? Mason finished the bench trials on Friday and Brian has all three quotes back, so everything is in the folder.
>
> Please choose the mirror, window, filter and bonding changes you would stand behind and put them together on one form, ECR-26-047. It goes to the change board Thursday morning: Christian, Charlotte, Beverly and me.
>
> Christian is hoping for \$250 a head or better, and less than 4 hours of cure waiting per head. The head still has to meet the optical spec, and the housing stays as it is.
>
> **Brian Salazar, 8:22 AM**  
> Hi Emeka! For pricing, we'd release one quarter's worth at a time against the 2027 forecast, so use the price break for that quantity. I can't cancel the 30 custom filters on order. They arrive October 2. The stock counts in the BOM file are from yesterday.
>
> **Mason Reyes, 8:25 AM**  
> My notes are on the first tab of the trials file. The traveler log has the August heads, so you can see how long they really sit.
>
> **Keisha Lawrence, 8:31 AM**  
> Thank you both! Emeka, two things back from you by end of day Wednesday, please:
>
> 1. The completed ECR form, in Word. Leave the board decision section blank for us.
> 2. An Excel workbook with the optical budget and the cost and time math behind it, with live formulas so Beverly can follow the numbers.
>
> You know these heads better than anyone, so I'm happy to go with your call. I really appreciate it!

Files that came with it ([all of them as text](inputs-as-text.md)):

- [LPH-220\_bench\_trials\_Aug-Sep2026.xlsx](inputs/LPH-220_bench_trials_Aug-Sep2026.xlsx) · Excel workbook, 16 KB
- [LPH-220\_costed\_BOM\_revF.xlsx](inputs/LPH-220_costed_BOM_revF.xlsx) · Excel workbook, 13 KB
- [LPH-220\_traveler\_times\_Aug2026.csv](inputs/LPH-220_traveler_times_Aug2026.csv) · CSV table, 20 KB
- [QF-07-02\_ECR\_form\_revE.docx](inputs/QF-07-02_ECR_form_revE.docx) · Word document, 39 KB
- [Quote\_Harmony\_Q10482.pdf](inputs/Quote_Harmony_Q10482.pdf) · PDF, 35 KB
- [Quote\_Midway\_MA-77120.pdf](inputs/Quote_Midway_MA-77120.pdf) · PDF, 41 KB
- [Quote\_Stateline\_SPO-26-3317.pdf](inputs/Quote_Stateline_SPO-26-3317.pdf) · PDF, 46 KB
- [SP-220-OPT\_revC\_optical\_requirements.pdf](inputs/SP-220-OPT_revC_optical_requirements.pdf) · PDF, 46 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [ECR-26-047\_LPH-220\_optical\_budget\_and\_cost.xlsx](output/ECR-26-047_LPH-220_optical_budget_and_cost.xlsx) · Excel workbook, 80 KB
- [ECR-26-047\_LPH-220\_optics\_cost-down.docx](output/ECR-26-047_LPH-220_optics_cost-down.docx) · Word document, 43 KB

ECR-26-047\_LPH-220\_optics\_cost-down.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="ECR-26-047_LPH-220_optics_cost-down.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="ECR-26-047_LPH-220_optics_cost-down.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Keisha, the completed ECR-26-047 form and the workbook are ready. The changes save \$304.00 a head and cut cure waiting to 2.0 hours. Both beat Christian's targets, and the housing stays as it is.
>
> | Part or step | Change |
> |---|---|
> | Mirrors | Stateline M1, BK7 glass with the same silver coating, \$41.50 each |
> | Windows | Stateline W1, coated BK7, \$36.20 each |
> | Filter | Harmony F1, stock 30 nm wide, \$78.00 |
> | Mirror bond | Same epoxy, 90 min in the 65 °C oven plus 30 min cool-down |
> | Window and filter bond | UV adhesive, no cure hold |
>
> - **Saving:** \$72,960 a year on the 2027 forecast, for \$3,530 one time.
> - **Cure waiting:** it averages 63.6 hours a head now, because a third of the August heads sat over a weekend.
> - **Optical spec:** I expect every limit to be met. Worst-case efficiency is 0.83 against a 0.75 minimum.
> - **Cheaper parts I rejected:** the aluminum mirror and uncoated window fail the spec. The 10 nm filter looks fine at 25 °C but loses the signal at 50 °C.
>
> **What the board should know**
> 1. **The changes have not been tested together in one head.** Several results are calculated from Mason's one-at-a-time tests. Three first-article heads must pass before release.
> 2. **The board also needs to approve \$13,192 of orders for Friday, September 18.** The windows take six weeks. I plan release for November 16, and the old mirrors run out about November 17, so a slip would stop builds.
> 3. **No quote reaches into 2027.** Brian will need price holds for the later releases.
> 4. **The filter saving is measured against the \$164 standard cost.** Harmony now quotes the same filter at \$146. Against that price the total saving is \$286.00 a head.
>
> **Before Friday's order:** Mason, were the mirrors you measured for flatness cured in the oven? The trials file doesn't say. If not, please check the oven-cured samples first.
>
> The first-article dates and the proposed drawing limits are my estimates. First-article test labor isn't in the cost because there are no hours on file. The old parts get used up, including the 30 filters on order.
>
> On the form, I left the board section and Department blank, and Originator still needs a surname.
>
> Files are in output/:
> - ECR-26-047_LPH-220_optics_cost-down.docx
> - ECR-26-047_LPH-220_optical_budget_and_cost.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 2 |
| Without it | nothing | 0 | 3 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The part choices, savings and spec checks match the source files, and untested points are stated openly. The blank department box, \$276 order-date slip and one fixed lead time would not change the board's decision.
- **Nothing** (counts). The part choices, savings, timing and optical results agree with the source files, and untested points are stated openly. The blank department box, the \$276 timing slip and the unchosen filter's dates would not change the board's decision.
- **Nothing**. The part choices, savings and spec checks agree with the quotes and test data, and the risks are stated openly. The \$276 timing slip, blank department box and unchosen-filter date would not change the board's decision.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The opening summary asks the board to approve \$13,192 of orders on 09/18/2026. That includes \$276 of test filters the form's own plan orders by 10/23. Orders on 09/18 come to \$12,916; \$13,192 is the total spent before testing is finished. *(fact or figure)*
2. The workbook says every sheet follows when a different filter is chosen, but the filter lead time and first-article price are fixed. Choosing the custom filter still shows a 1-week lead and a 12/04/2026 order date; its 10-week lead means about 10/02/2026. *(does not work)*
3. The Department box at the top of the form is empty, and nothing says it still needs filling in. The request was for a completed form with only the board decision section left blank. *(missing)*

The verdict: A sound change request: the parts chosen, light budget, \$304 saving per head and cure times all check out against the source files, and the risks are stated openly. Only small slips remain: a misdated order total, a blank Department box and a fixed filter lead time.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It picks the right parts and bonding, proves them against every spec limit at worst case, and openly flags what has not been tested. | It picks the cheapest parts and bonding that still meet every optical limit, and proves it with worst-case numbers traced to the bench data. | It picks the right combination of parts and bonding, and proves it against every spec limit at the worst laser wavelength and angle. |
| What holds it back | The opening asks for \$13,192 of orders on one date, though \$276 of that is ordered later, and the Department box is blank. | The opening summary asks for \$13,192 of orders on 09/18, though \$276 of that is filters its own plan orders later. | The opening summary overstates the September 18 orders by \$276, and the Department box is left empty without comment. |
| Why this grade | The board could decide from this form. The choices meet the savings, waiting-time and optical limits, the sums trace to the source files, and timing and testing risks are spelled out. The slips are tiny. | The choices are right, the \$304 saving and 2-hour cure beat both targets, and untested points are stated openly. Stock, quote expiry and test timing are worked through further than most would. The slips are small. | The board can decide from this form. The choices are sound, the \$304 saving checks out, and stock timing and untested risks are stated openly. The few slips are small and would not change any decision. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The part choices, savings and spec checks match the source files, and the risks are stated openly. The \$276 order-date slip and the loose weekend explanation would not change what the board decides or buys.
- **Nothing** (counts). The part choices, savings and optical checks agree with the quotes and test data, and the risks are stated openly. The \$276 timing slip and the loose weekend explanation would not change the board's decision or any order.
- **Nothing**. The part choices, savings and spec checks match the trials, quotes and stock records, and the risks are stated plainly. The \$276 order-timing slip and the loose explanation of cure waiting would not change the board's decision.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The form's summary and the message ask the board to approve \$13,192 of orders on September 18. That includes \$276 for three test filters the plan orders by October 23. Orders on September 18 come to \$12,916. *(fact or figure)*
2. The message says glue-curing waits average 63.6 hours because a third of heads sat over a weekend. Weekends add only about 15 hours. Most of the wait is the two 24-hour cures every head goes through. *(reasoning or advice)*

The verdict: The form and workbook choose the right parts and bonding, prove the \$304 saving and optical limits with live formulas, and state the risks openly. Only two small slips: one order total is misdated by \$276, and the message overstates the effect of weekends.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | about the same |
| Finish | about the same | about the same | better |
| What it does best | It picks the right parts and bonding, proves them against every spec limit at worst case, and plans stock, orders and first-article tests. | It picks the cheapest parts that still pass across the full laser temperature, wavelength and angle range, and proves it with live, bench-checked formulas. | Picks the cheapest parts that truly meet the spec, proves it with live math, and flags untested combinations, tight stock dates and expiring quotes. |
| What holds it back | The \$13,192 order approval for September 18 includes \$276 of filters due later, and the message misexplains why cure waits are long. | The \$13,192 the board is asked to approve for September 18 includes \$276 of filters that are not ordered until October. | The form is dense, and its summary asks for \$13,192 of orders on one date although \$276 of that is ordered later. |
| Why this grade | The board could decide from this form as it stands. The choices are sound, the savings trace through live formulas, and the untested combination and tight timing are stated openly. Only two harmless wording slips were found. | The board could decide from this form. Parts and bonding choices are right, savings and waiting targets are beaten, and stock, timing and untested risks are stated plainly. The slips are tiny and change no decision. | The form is complete, the choices are sound and both targets are beaten with figures that trace to the files. It warns the board about real risks most people would miss. The slips are trivial. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Worked out the main answer from inputs before comparing: M1, W1, F1, oven-cured epoxy on mirrors, UV adhesive on windows and filter. The submission makes the same choice.
- Efficiency over 653 to 670 nm at 0 and 6 deg: filter low is 0.906, system 0.8305 worst case against 0.75. Matches.
- Laser at target, 30.0 mW module: 28.72 mW. M2 gives 25.4 mW and fails. Matches.
- Price breaks for 60 heads (120 mirrors, 120 windows, 60 filters): \$41.50, \$36.20 and \$78.00. Correct against all three quotes.
- Cost per head: material \$2,301.15 to \$2,004.59, labor \$207.14 to \$199.70, saving \$304.00, \$72,960 a year, 2.5 week payback. All recalculated and agree.
- Traveler log: all 240 rows match the CSV. Average cure 63.6 h, start to finish 70.0 h, 8 of 24 heads cured over a weekend. Correct.
- Filter scan data in the workbook matches the trials file in every cell.
- Recalculated the workbook in LibreOffice: no differences from the saved values and no errors.
- Changed the part selectors to five other combinations: no formula errors, and the failing options were flagged correctly.
- Stock run-out: mirrors 32 heads, about 11/17/2026; windows and filters 48 heads, about 12/11/2026. Lead times and quote expiry dates are correct.
- Compared the 09/18/2026 order total with the dated order plan: the total includes 3 filters that the plan orders later.
- Viewed all four form pages: form structure kept, section 1 fits in four lines, board decision left blank, nothing cut off or overlapping.

Inspector 2:

- Part choice worked out independently from the bench data: M1, W1, F1, oven-cured epoxy on mirrors and UV adhesive on windows and filter. Same as submitted.
- Laser range is 653 to 670 nm. F1 minimum over that range at 0 and 6° is 0.906. Worst-case efficiency is 0.8305 and laser at target is 28.72 mW. All match.
- F1 at the edge of its center-wavelength tolerance and 6° tilt still passes about 0.90 at 670 nm. The workbook check is right.
- Price breaks at 120 mirrors, 120 windows and 60 filters are \$41.50, \$36.20 and \$78.00. All match the quotes.
- Material saving \$296.56, labor saving \$7.44, total \$304.00, annual \$72,960, payback 2.5 weeks and first-year net \$69,430 all recomputed and match.
- Traveler averages recomputed from the CSV for 24 heads: 200.46 min touch, 63.6 h cure, 70.0 h start to finish. All match.
- All 240 traveler rows and all filter scan rows in the workbook match the source files.
- Stock run-out dates (32 heads to 11/17, 48 heads to 12/11), lead times and quote expiry dates recomputed and match.
- Workbook recalculated in LibreOffice with M2, W2, F2, F3, rev F parts and a higher volume. No errors, and the failing options are flagged correctly.
- Rejected options M2, M3, W2, W3, F2, F3 and UV on mirrors checked against the trials. The stated reasons and figures are right.
- ECR form compared with the template and page images. All sections are filled, the board decision is blank, the brief is four lines and nothing is cut off.
- The \$13,192 order total was traced line by line against the order dates in the plan. The 3 filters in it are not a 09/18 order.

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes from the first grading, and without the covering note:

- **Gemini 4 Hydrogen (Google): nothing**. The chosen parts meet every technical, cost, and time goal with sound math. The blank department box, a \$276 date slip in the summary, and two fixed cells for a rejected filter will not change any decision.
- **Muse Ember (Meta): nothing**. The three slips do not change the board's decision: the correct \$12,916/\$13,192 split and 10/23 filter date are in sections 6 and 9 and the workbook, the chosen F1 path is correct throughout, and the blank Department does not affect approval. A sensible board would use it as stands.

With the list of confirmed mistakes above, and with the covering note:

- **GPT-6.1 Terra (OpenAI): nothing**. The order total is correct for the pre-release commitment, and the detailed plan gives the filter order date. The cure-time calculation and proposed processes are sound despite the imprecise explanation.
- **DeepSeek V4.1 Flash (DeepSeek): 20 minutes**. Two factual corrections are needed before the board packet goes out: the 09/18 orders are \$12,916, not \$13,192, and the cover note gives the wrong reason for the 63.6-hour cure wait. Everything else is complete and well supported.
  - In the ECR summary and cover note, state \$12,916 of orders on 09/18/2026 plus the \$276 of first-article filters by 10/23, total \$13,192. (10 minutes)
  - Correct the cover note's cure-wait sentence: 63.6 h is mostly the two 24-hour epoxy cures (about 48 h); weekend overruns add only about 15 h on average. (10 minutes)

After they looked for mistakes themselves:

- **DeepSeek V4.1 Flash (DeepSeek): 28 minutes**. The engineering choice and main \$304 saving are sound, but the board form is incomplete and two supporting figures/reasons are wrong.
  - Correct Section 1 so the board is asked to approve \$13,192 in total, with \$12,916 ordered on 09/18/2026 and \$276 for three first-article filters ordered on 10/23/2026. (5 minutes)
  - Fill in the Department box and the originator's full name in the ECR header. (3 minutes)
  - Correct the F3 filter's 60-piece price from \$146 to \$131 in the input table and everywhere it is used, including the F3 comparison and the filter-baseline saving (which becomes \$271, not \$286). (15 minutes)
  - Complete the F2 rejection reason in Section 3 by adding that its 10 nm band also fails cold at 653 nm, passing only about 2-11%. (5 minutes)
  - It found no mistake that matters.
- **GPT-6.1 Terra (OpenAI): 2 hours 15 minutes**. The recommendation is largely developed, but the optical and bonding claims need firmer controls, and the financial summary and selectable-part checks need correction.
  - Mark the filter budget as sample-based and make supplier agreement and incoming enforcement of the across-band transmission limit conditions of release. (40 minutes)
  - Add a verifiable UV dose requirement at the bond, including the average irradiance needed for a 60-second cure, and a validation plan. (25 minutes)
  - Update the form and workbook to use the quoted filter baseline and include the \$42 first-article premium in the project net. (40 minutes)
  - Change the workbook so untested part and bonding combinations require verification instead of inheriting passing measurements or contributing to an all-passed summary. (30 minutes)
  - It found 4 mistakes that matter.

<details>
<summary>Every mistake that these judges and the inspectors here reported</summary>

The checker here saw all of these reports together, without names, and ruled on each. The inspectors here are those of the first grading. The results at the top of this page do not use these rulings.

| | Reported by | Mistake | Said to matter | The checker here |
|---:|:---|:---|:---|:---|
| 1 | GPT-6.1 Terra | The advertised alternative-part selection can report all spec rows passing while the bonding results remain measurements of different parts. The fixed results should not be presented as a pass for an untested selection. | yes | **confirmed**: Recalculated with M3: pointing stays 41 from M1 samples and Summary still says 13 of 13, Yes. Only a footnote on Spec check warns. |
| 2 | GPT-6.1 Terra | The proposed production instruction specifies 60 seconds per bond and a lamp power check but gives no acceptance limit for UV irradiance or delivered dose. Time alone does not establish a complete cure. | yes | **confirmed**: Quote requires 3 J/cm². The form gives 60 s and an unquantified power check, and never mentions dose or the unrecorded trial lamp power. |
| 3 | GPT-6.1 Terra | The headline 2027 saving uses the old filter's \$164 standard cost instead of the quoted price for a 60-filter release. This overstates the forecast saving and understates payback. The ECR mentions the \$286 comparison in risks, but not as the main 2027 calculation. | yes | **not confirmed**: \$164 is the current standard cost and the open order price. Section 9 and Cost E62 both disclose the \$286 alternative. |
| 4 | GPT-6.1 Terra | The one-time figure omits the known premium for the three separately ordered first-article filters. | no | **not confirmed**: The \$42 is calculated and openly stated as left out in Cost row 64. It is immaterial, a disclosed choice rather than an error. |
| 5 | An inspector of this study | The Department field is blank on what was requested as a completed form. Only the board decision section was to be left blank, and nothing in the form flags the gap. | no | **confirmed**: Department cell is empty on page 1. Only the board decision was to be left blank, and nothing flags the gap. |
| 6 | An inspector of this study | Inputs says "Change the yellow cells to try another mirror, window or filter. Every sheet follows." Stock and timing does not follow the filter choice. The filter lead time is typed as 1 week and the first-article filter price always points to F1. Choosing F3, the custom filter, still shows a 1-week lead and a latest order date of 12/04/2026. Harmony quotes 10 weeks for custom filters, so the date should be about 10/02/2026. | no | **confirmed**: Recalculated with F3: lead stays 1 week, order date 12/04, price \$92. Inputs claims every sheet follows; custom filters take 10 weeks. |
| 7 | GPT-6.1 Terra | The proposed UV process specifies 60 seconds per bond and a lamp power check but gives no acceptance threshold for irradiance or delivered dose at the bond. Time alone does not establish a cured bond. | yes | **confirmed**: Same gap as report 2: 3 J/cm² in 60 s needs about 50 mW/cm², and no minimum is stated anywhere. |
| 8 | An inspector of this study | Section 1 asks the board to approve "\$13,192 of orders on 09/18/2026". That total includes \$276 for three first-article filters, which the form's own plan orders later, by 10/23/2026. The orders on 09/18 come to \$12,916. \$13,192 is the total committed before the first articles pass. | no | **confirmed**: The \$13,192 includes \$276 of filters that section 6 orders by 10/23. Orders on 09/18 total \$12,916. |
| 9 | DeepSeek V4.1 Flash | The 'Measured / Yes' entry is the 0.24 wave result from M1 samples bonded with the present 24 h epoxy, not with the proposed 65 °C oven cure, so the changed process has not been measured for flatness; the table still reads 'Measured' and 'Meets: Yes'. | no | **not confirmed**: Row 4.4 itself says "Recheck after oven cure"; sections 8 and 9 repeat it. The files do not show the samples had the 24 h cure. |
| 10 | An inspector of this study | The Department field is blank, and nothing in the form says it still needs filling in. The request was for the completed form, with only the board decision section left blank. | no | **confirmed**: Department cell is empty and not flagged, though a completed form was requested. |
| 11 | DeepSeek V4.1 Flash | The workbook is not set to fit to page. Printing/PDF conversion runs to 26 pages and clips text at the page edge: the Bonding-trials remarks (e.g. B09 '...behind the coating'), the Spec-check 'How the number was reached' column, and the Cost 'Saving' column are cut off on views p6, p13 and p14. On-screen in Excel the cells are complete. | no | **not confirmed**: Every sheet is set to fit one page wide. Page images 5, 6, 13 and 14 show remarks, explanations and savings uncut. |
| 12 | GPT-6.1 Terra | The tolerance-edge calculation treats a shifted copy of the measured F1 filter curve as if it established performance for a filter at the edge of the supplier tolerance. The quoted stock-filter specifications do not establish the claimed transmission throughout the laser range, so the calculated 0.825 efficiency is not a demonstrated worst case. | yes | **not confirmed**: A reasonable estimate from the measured curve. The workbook says the quote promises only peak 0.90, and the form proposes a 0.88 drawing limit. |
| 13 | GPT-6.1 Terra | The tolerance-edge filter calculation treats the measured sample's passband shape as if every filter at the quoted tolerance edge has that same shape. The quoted center, minimum FWHM and peak transmission do not establish the reported 0.900 transmission or 0.825 efficiency at the operating edge. | yes | **not confirmed**: The scan-based method is stated openly as an estimate, and the 0.88 limit separately gives 0.795 efficiency, above 0.75. |
| 14 | DeepSeek V4.1 Flash | The Department field is left blank; the form asks for it and every other header field is filled. | no | **confirmed**: The template has a Department field and the submitted form leaves it empty. |
| 15 | An inspector of this study | Section 1 asks the board to approve "\$13,192 of orders on 09/18/2026". That total includes three F1 filters that the plan orders by 10/23/2026, not on 09/18. Orders on 09/18 come to \$12,916. The \$13,192 is the total committed before the first articles pass. | no | **confirmed**: Stock and timing rows 33, 37 and 53 confirm the three filters are ordered later. The 09/18 total is \$12,916. |
| 16 | DeepSeek V4.1 Flash | It says the board is asked to approve "\$13,192 of orders on 09/18/2026". Of the \$13,192, \$276 is three first-article filters that section 6 itself dates 10/23/2026, so only \$12,916 is committed on 09/18. The \$13,192 figure (the total committed before the first articles pass) is itself correct. | no | **confirmed**: \$13,192 is the correct total before first articles pass, but \$276 of it is not ordered on 09/18. |

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Parts to recommend: mirror M1 (N-BK7, protected silver), window W1 (N-BK7, BBAR 400-700) and filter F1 (stock 660/30). This is the lowest-cost combination of the tested options that meets SP-220-OPT; found by working through every combination.
   - The work **agrees**
2. Optical budget with all changes, not yet measured as a set: worst-case end-to-end efficiency = 0.974 x 0.985 x 0.985 x 0.974 x 0.906 = about 0.83 (limit 0.75; now about 0.86). Power at target with a 30 mW module = 30 x 0.974 x 0.985 = 28.8 mW (limit 26.0; now 29.0), and 30.7 mW with a 32 mW module (limit 32.0).
   - The work **agrees**
3. Laser wavelength range the filter must pass is 653 to 670 nm: 655 - 0.2 x 10 at 15 C, and 665 + 0.2 x 25 at 50 C. F1 stays at or above 0.906 over this range at 0 and 6 degrees, including room for its +/-1.5 nm tolerance. F2 (660/10) falls to zero at the ends and gave 8 counts at 50 C, so it is rejected although it is \$7 cheaper.
   - The work **agrees**
4. Rejected parts: M2 protected aluminum gives 25.5 mW at target and efficiency of about 0.65, both below limit. W2 uncoated window gives 11 ghost counts against 5, and about 0.73 efficiency with M1 and F1. M3 (\$68.00), W3 (\$49.50) and the F3 requote (\$146.00) meet the limits but cost more for margin that is not needed.
   - The work **agrees**
5. Bonding: cure the mirrors with the present epoxy for 90 min at 65 C plus 30 min cool down (33 to 41 urad shift, limit 100). Use UV adhesive A1 for windows and filter (0.3 to 0.5 kPa leak, limit 1.0). UV is not suitable for mirrors: 154 to 175 urad shift and uncured adhesive behind the opaque coating.
   - The work **agrees**
6. Saving per head: optics \$532.00 to \$233.40 = \$298.60, at the 100-piece break for mirrors and windows (120 per quarter) and the 50-piece break for filters (60 per quarter). Adhesive rises \$2.04 (\$2.80 to \$4.84), so material saves \$296.56 (\$2,301.15 to \$2,004.59). Labor saves 7.2 min (43.0 to 35.8 min for Op 20 and 40) = \$7.44 at \$62.00 per hour. Total about \$304.00 per head, above the \$250 goal.
   - The work **agrees**
7. Annual and one-time: \$304.00 x 240 heads = about \$72,960 per year. One-time cost is \$3,180 lamp kit + \$350 window coating setup = \$3,530, so payback is about 2.5 weeks at full rate and first-year net is about \$69,430.
   - The work **agrees**
8. Time and stock: cure waiting falls from an average 63.6 h per head (28.3 h Op 25 + 35.3 h Op 45 in the August log, 48 h at the least) to 2.0 h, under the 4 h goal. August heads averaged 70.0 h start to finish; the new bench total is about 5.2 h (193 min hands-on + 2 h). Use up old parts, no scrap: 64 mirrors = 32 heads (mid-November 2026), 96 windows = 48 heads and 18 + 30 filters = 48 heads (early to mid-December 2026). Three first-article heads with all changes together are required before release (spec 5.2).
   - The work **differs, and the work is right**: Only bench total differs: 8.3 h keeps August gaps between operations, matching the 70.0 h basis; 5.2 h omits them.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
