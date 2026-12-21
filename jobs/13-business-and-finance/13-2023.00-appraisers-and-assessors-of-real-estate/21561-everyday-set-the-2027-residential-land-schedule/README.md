# Set the 2027 residential land schedule

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Appraisers and Assessors of Real Estate](../README.md) › everyday assignment for O\*NET task 21561

> **O\*NET task:** Establish uniform and equitable systems for assessing all classes and kinds of property.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Using recent land sales, set new residential land rates for one map area of a Missouri county, test them, and value all 1,227 parcels. |
|:---|:---|
| Employer (invented) | Tillery Marsh Valuation Services, St. Louis, MO |
| To hand over | Word land schedule and Excel workbook with sales analysis, ratio test and parcel values |
| Time a person needs from scratch | **24 hours** (three estimates: 22, 24, 26) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 10 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Latoya Boudreaux, Assessor, Gravois County  
> **To:** Selam Burns, Tillery Marsh Valuation Services, St. Louis (selam.burns@tillerymarsh.com)  
> **Date:** Monday, November 9, 2026  
> **Subject:** Map Area 10 residential land schedule for 2027
>
> Selam,
>
> Map Area 10 is the next land schedule we need from you for the 2027 reassessment. I have attached our 2025-2026 schedule, the land sales since January 2024 and the current parcel roll.
>
> Please send back two things:
>
> 1. The new residential land schedule for 2027-2028, in Word, laid out like the current one. It goes in our land manual. My clerks use it at the counter and I take it to the Board of Equalization.
> 2. An Excel workbook showing how you got the rates from the sales, how the new schedule tests against those sales, and the 2027 land value for every parcel on the roll next to its 2025 value.
>
> Values are as of January 1, 2027. Trend sale prices at 0.35 percent for each whole month from the sale date to that date, straight line. That is our countywide figure and all the areas are using it. I want each neighborhood's median ratio between 95 and 105 percent, with a COD of 15 or less.
>
> The influence percentages have not been tested in years. Keep the ones the sales support and change the ones they don't. Leave the UB and CG amounts as they are.
>
> I also need an answer on Weiss Road. Last year, owners on the north side (1020) appealed because similar lots across the street in 1030 were valued lower, and the Board cut five of them. Tell me whether the two neighborhoods should have the same rates, and put the answer and the reason in the basis section of the schedule so I can point to it.
>
> None of the Board's 2025 changes carry forward. Run every parcel through the new schedule.
>
> Old Fenwick has few land sales, so Sven Simpson added improved sales there on the second tab.
>
> I need both files by Friday, November 20.
>
> Thank you,  
> Latoya Boudreaux

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Area10\_land\_sales\_2024-2026.xlsx](inputs/Area10_land_sales_2024-2026.xlsx) · Excel workbook, 19 KB
- [Area10\_land\_schedule\_2025-2026.docx](inputs/Area10_land_schedule_2025-2026.docx) · Word document, 40 KB
- [Area10\_parcel\_roll\_2026-11-05.csv](inputs/Area10_parcel_roll_2026-11-05.csv) · CSV table, 100 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Area10\_land\_analysis\_2027.xlsx](output/Area10_land_analysis_2027.xlsx) · Excel workbook, 417 KB
- [Area10\_land\_schedule\_2027-2028.docx](output/Area10_land_schedule_2027-2028.docx) · Word document, 41 KB

Area10\_land\_schedule\_2027-2028.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Area10_land_schedule_2027-2028.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Area10_land_schedule_2027-2028.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Latoya,
>
> The 2027-2028 schedule and the workbook behind it are ready. Every neighborhood meets your ratio and COD targets.
>
> **Weiss Road:** 1020 and 1030 should have the same rates, and now they do. After adjusting for lot size and influences, the two sides differ by about \$110 on a \$56,500 base lot, across 29 sales. The old gap came from the 1030 rate, which was carried forward from 2023 and not set from sales. The fix raises 1030 further; it does not lower 1020. The answer and reason are at the top of page 3 of the schedule.
>
> | Nbhd | Base rate, 2025 | Base rate, 2027 | Median ratio | COD | Change in total land value |
> |---|---|---|---|---|---|
> | 1010 | \$36,500 | \$46,500 | 99.5% | 5.4 | +29% |
> | 1020 | \$46,000 | \$56,500 | 100.8% | 7.9 | +25% |
> | 1030 | \$39,000 | \$56,500 | 102.1% | 5.4 | +47% |
> | 1040 | \$72,000 | \$78,500 | 99.7% | 6.7 | +11% |
> | 1050 | \$84,000 | \$96,000 | 99.6% | 4.5 | +20% |
> | 1060 (first acre) | \$70,000 | \$83,500 | 102.2% | 5.9 | +23% |
>
> The ratios use the same sales that set the rates, so they show fit, not an independent check. The change column leaves out the 18 new Plat 5 parcels, which have no 2025 value.
>
> **Influences**
> - **Kept:** traffic, railroad and flood plain.
> - **Steep topography:** goes from -10 to -20 percent.
> - **Lakefront:** goes from +30 to +45 percent.
> - **Cul-de-sac:** goes from +5 percent to zero. This was the closest call. Keeping +5 would add about \$351,000 over 95 parcels.
>
> **How I handled the sales**
> - I used all 99 sales coded valid. Where the buyer razed the house, I added the demolition cost to the price.
> - Old Fenwick combines its 10 land sales with Sven's 15 improved sales. The two sources agree within about \$500 on the base lot.
>
> **Before you go to the Board**
> - **The five 1020 parcels the Board cut:** they rise 47 to 55 percent from the Board's values. None of the five fronts Weiss Road. The Board also changed one parcel in 1040 and one in 1050, and those are run through the new schedule too.
> - **1030 sales count:** the current schedule says there were only two valid sales from January 2022 through October 2024. Your file has seven from January through October 2024 alone. Please find out why before someone asks.
> - **Increases over 15 percent:** land rises more than that on 911 parcels. As I recall, Section 137.115 requires a physical inspection before a parcel's total assessed value goes up more than 15 percent. I had no way to look it up here, so please confirm with county counsel.
> - **Saline Ridge Plat 5:** the new lots average \$82,000, but the builder paid \$58,000 to \$59,500 a lot in bulk. Those sales are coded invalid and were not used. Expect the builder to cite them.
> - **Thin evidence:** the 1060 rate over 5 acres rests on two sales.
>
> The adoption date is blank for you to fill in.
>
> Selam Burns  
> Tillery Marsh Valuation Services
>
> Files are in output/:
> - Area10_land_schedule_2027-2028.docx
> - Area10_land_analysis_2027.xlsx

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

- **Nothing**. All 1,227 parcel values and every neighborhood's test results recalculated correctly and meet the targets. The schedule matches the current layout, and the Weiss Road answer is clear and backed by the sales.
- **Nothing** (counts). My recalculation matched all 1,227 parcel values and every neighborhood's test result, and all targets are met. The schedule follows the current layout and gives a clear, supported Weiss Road answer she can point to.
- **Nothing**. All 1,227 parcel values match an independent recalculation, every neighborhood meets the assessor's accuracy targets, and the Weiss Road question gets a clear, sales-backed answer. The schedule follows the current layout and only awaits her adoption date.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The schedule and workbook do everything the assessor asked: sales-based rates that meet her accuracy targets, tested influence percentages, a clear Weiss Road answer, and correct 2027 values for all 1,227 parcels. Recalculating every parcel value turned up no mistakes.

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
| What it does best | All 1,227 parcel values follow the new schedule exactly, and every rate and influence change traces back to the sales through live formulas. | All 1,227 parcel values and the neighborhood ratios recompute exactly from sales-based rates, and Weiss Road gets a clear, defensible answer. | Rates, influence changes and the Weiss Road answer all trace through live formulas to the sales, and all 1,227 parcel values recalculate correctly. |
| What holds it back | Useful warnings, such as thin sales over five acres and the missing earlier 1030 sales, sit only on a back sheet of the workbook. | Cautions such as thin data over five acres and the unexplained 1030 sales count sit in workbook notes, where the assessor may miss them. | Useful warnings, such as the thin evidence for large tracts and the 47 percent rise in 1030, sit in the workbook with no covering note. |
| Why this grade | Both files are ready to use. The rates meet every target, my recalculation matched every parcel, and the Weiss Road answer is clear and backed by sales. Most professionals would test and document less. | The schedule is ready for the manual, every value checks out, and all ratio targets are met. Influences were tested against sales, and the Weiss Road answer can be used before the Board. Few professionals would be this thorough. | The schedule matches the county's layout, every neighborhood meets the ratio targets, and the Weiss Road answer is clear and defensible before the Board. Checks found no errors that matter, and the workbook flags risks many appraisers would miss. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Recalculating all 1,227 land values and every accuracy test gave the same figures. The rates follow from the sales, the targets are met, the Weiss Road answer is clear, and the schedule matches the current layout.
- **Nothing** (counts). I recalculated all 1,227 parcel values and every neighborhood's test results, and they match. The rates follow from the sales, all targets are met, and the Weiss Road answer is clear and where she asked for it.
- **Nothing**. Both files are complete. I recalculated all 1,227 land values and they match. Every neighborhood meets the accuracy targets, the Weiss Road answer is clear and backed by sales, and only the adoption date is left for the assessor.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The schedule and workbook are sound: the rates follow from the sales, all 1,227 parcel values recompute exactly, every neighborhood meets the accuracy targets, and the Weiss Road question gets a clear, supported answer. No mistakes were found.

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
| What it does best | Sets every rate and influence from the sales, then applies them correctly to all 1,227 parcels with a fully traceable workbook. | Rates trace by live formulas from all 99 valid sales to all 1,227 parcel values, with a clear, defensible Weiss Road answer. | Rates, influences and the Weiss Road answer all trace to the sales, and every one of the 1,227 parcel values recalculates correctly. |
| What holds it back | The Weiss Road answer sits deep in plain text on page 3, and some rates rest on few sales. | The least certain rates, such as 1060 over five acres and small-lot deductions, get little caution in the schedule itself. | The thin evidence behind the over-5-acre and small-lot rates is disclosed in the message and workbook but barely shown in the schedule itself. |
| Why this grade | Every neighborhood meets the assessor's targets, my recalculation matched all 1,227 parcel values, and the Weiss Road answer is clear and backed by sales. It also warns her about likely appeals and legal issues. | Every parcel value I recalculated matched, all targets are met, and the schedule keeps the county's layout. It settles Weiss Road with evidence and warns the assessor about appeal risks most professionals would leave unmentioned. | Both files are ready to use, every neighborhood meets the targets, and Weiss Road gets a clear answer backed by sales. It also warns the assessor about problems she will face at the Board, which most would miss. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Compared all 113 land sales and 15 improved sales in the workbook with the county file: no transcription differences. Demolition add-back, whole-month counts and the 0.35% trend all matched my own calculation.
- Recomputed median ratio and COD by neighborhood from scratch: 1010 99.5/5.4, 1020 100.8/7.9, 1030 102.1/5.4, 1040 99.7/6.7, 1050 99.6/4.5, 1060 102.2/5.9. All match and all meet the targets.
- Ran my own joint fit of size rates and influences on the 99 land sales plus the 15 abstracted sales: TR -10%, RR -14%, TS -20%, FP -25%, LF +44%, CL +1%. This supports every influence kept or changed.
- Checked the Step 2 base rates against the same fit: each schedule base rate is within its margin of error.
- Weiss Road: the workbook regression shows a \$110 difference with a standard error of \$1,831 on 29 sales. The answer and reason are in the basis section, at the top of page 3 as the message says.
- Ran all 1,227 parcels through the 2027 schedule, including two-influence, UB, CG and under-one-acre cases: no differences from the workbook.
- Ran the 2025 schedule against the roll: it reproduces every 2025 value except the 7 BOE parcels and the 18 new Plat 5 parcels, as stated.
- Neighborhood totals and percent changes, 911 parcels over 15%, 95 CL parcels, and 41 platted lots and 8 acreage tracts beyond the sales range: all confirmed.
- Five 1020 Board reductions equal the 2025 schedule at 1030 rates, and none of the five fronts Weiss Rd: confirmed.
- Seven valid 1030 sales from January through October 2024: confirmed.
- Both worked examples in the schedule (\$53,400 and \$127,000) recomputed correctly.
- Schedule compared with the 2025-2026 original: same sections, tables, rules, header and updated footer. UB and CG are unchanged.
- The physical inspection rule over 15% in Section 137.115 matches my knowledge of the statute, and the message properly flags it for counsel.
- Viewed the three schedule pages and most of the workbook page images: no unreadable, overlapping or broken content. No error values in the workbook cells.

Inspector 2:

- Rebuilt trended prices for all 113 land sales and 15 improved sales (whole months to 1/1/2027, 0.35% straight line, demolition cost added): trended ratios reproduce the workbook; 99 valid sales, 14 excluded by county code.
- Re-ran the size regressions for 1010, 1020/1030, 1040, 1050 and 1060 independently: every coefficient matches and rounds to the schedule rates.
- Checked the influence percentages with a separate joint regression: TR -10, RR -14, TS -20, FP -25, LF +44, CL about 0; all consistent with the selected percentages.
- Recomputed median ratio and COD by neighborhood and by influence code: all match; every neighborhood is within 95 to 105 percent and COD is under 8.
- Ran all 1,227 parcels through the new and old schedules in separate code: no differences in the 2027 values or the 2025 schedule values; only the seven Board parcels and 18 new-plat parcels depart from the roll.
- Compared roll and sales data: no mismatches in lot size, acreage, influence codes, address or dimensions; 2025 values carried over exactly.
- Checked Weiss Road: \$110 difference, standard error about \$1,831, frontage medians of 95 and 96 percent, and the five Board cuts matching the 2025 1030 rates all hold.
- Checked message claims: 911 parcels over 15 percent, 47 to 55 percent rises, seven 2024 sales in 1030, Plat 5 average of \$82,000, \$351,000 cul-de-sac effect, neighborhood change percentages; all hold.
- Worked both examples in the schedule: \$53,400 and \$127,000 are correct.
- Compared the Word schedule with the current one: same sections, tables, rules, header and footer, with the cycle updated; the Weiss Road answer and reason are in the basis section.
- Recalculated the workbook in LibreOffice: no changed values or errors; page images and chart are readable and the chart ranges are correct.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Usable evidence: 99 of the 113 land sales are coded V (1010: 10, 1020: 14, 1030: 15, 1040: 22, 1050: 23, 1060: 15); the 14 X-coded sales are excluded. Adjusted price = sale price x (1 + 0.0035 x whole months to 1/1/2027), plus demo cost on razed-house sales. The 15 improved sales in 1010 give land by subtracting dwelling and other-improvement RCNLD from trended price.
   - The work **agrees**
2. Base lot values supported by the sales (about +/-4 percent is reasonable): 1010 about \$46,000 at 7,000 SF (land sales about \$45,900, abstraction median about \$46,400); 1020 about \$56,000 at 10,000 SF; 1030 about \$56,000 at 10,000 SF; 1040 about \$78,000 at 12,000 SF; 1050 about \$96,000 at 15,000 SF. 1060 homesite about \$83,000 to \$84,000, next 4 acres about \$15,000 to \$16,000 per acre, over 5 acres about \$9,000 to \$10,000 (thin evidence).
   - The work **agrees**
3. Size rates: the add per SF over base rises to about \$1.90 to \$2.50, roughly double the 2025 rates (\$0.80 to \$1.20), because larger lots were undervalued; the deduct per SF under base is about \$2.60 to \$3.50 (less certain, few small-lot sales, especially in 1010).
   - The work **agrees**
4. Weiss Road: 1020 and 1030 should share one set of rates. Adjusted to a 10,000 SF lot without influences, the sales give medians of about \$55,300 (1020) and \$55,100 (1030) and means of about \$56,000 and \$56,200. The 2025 gap (\$46,000 against \$39,000) traces to 1030 being carried forward from 2023 on two sales; the 2025 schedule tests at 0.81 in 1020 and 0.68 in 1030.
   - The work **agrees**
5. Influences: keep TR -10% (sales show about -10%, 10 sales), RR -15% (about -14%, only 4 sales) and FP -25% (about -25%, 5 sales). Change TS from -10% to about -20% (10 sales), LF from +30% to about +45% (8 sales) and CL from +5% to 0% (about +0.5%, 12 sales). UB stays \$500 and CG \$0.
   - The work **agrees**
6. Ratio test with those rates: overall median about 1.00, COD about 6, PRD about 1.00 to 1.01; each neighborhood median falls within about 0.99 to 1.02 and each COD is under 8, so all meet the 95 to 105 percent and COD 15 limits. The 2025 schedule tests at an overall median of about 0.82 and COD of about 10.
   - The work **agrees**
7. Roll: all 1,227 parcels get a 2027 value (9 CG at \$0, 7 UB at \$500). With rounded rates near those above, the total is about \$85.1 million against \$68,152,500 for 2025 (within about 3 percent for other reasonable rates). Excluding the 18 new-plat lots with no 2025 value, the increase is about 23 percent; by neighborhood about 1010 +29%, 1020 +24%, 1030 +46%, 1040 +10%, 1050 +20%, 1060 +22%.
   - The work **agrees**
8. The 7 parcels marked BOE 2025 (5 in 1020, 1 in 1040, 1 in 1050) are revalued by the new schedule with no override, and the 18 NEW PLAT 2026 lots are valued at 1040 rates with no 2025 comparison.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
